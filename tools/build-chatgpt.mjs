#!/usr/bin/env node
// Assembles the ChatGPT plugin package from this repository and checks it against
// OpenAI's listing limits.
//
//   node tools/build-chatgpt.mjs
//
// Output: dist/chatgpt/rankinai/ (plugin.json, mcp.json, assets/, skills/) and, when the
// system `tar` can write ZIP files (Windows 10+, macOS, most Linux), a ZIP next to it.
// The skills are copied from skills/, so the Claude plugin and the ChatGPT package
// always ship the same seven skills. No dependencies; Node 18 or later.
import { execFileSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const chatgptDir = path.join(root, 'chatgpt')
const outRoot = path.join(root, 'dist', 'chatgpt')
const outDir = path.join(outRoot, 'rankinai')

const errors = []
const fail = (message) => errors.push(message)

// The shared references must match in every skill before anything ships.
try {
  execFileSync(process.execPath, [path.join(root, 'tools', 'sync-shared.mjs'), '--check'], { stdio: 'pipe' })
} catch (error) {
  fail(`shared references are out of sync:\n${error.stderr}`)
}

const plugin = JSON.parse(fs.readFileSync(path.join(chatgptDir, 'plugin.json'), 'utf8'))
const mcp = JSON.parse(fs.readFileSync(path.join(chatgptDir, 'mcp.json'), 'utf8'))
const claudePlugin = JSON.parse(fs.readFileSync(path.join(root, '.claude-plugin', 'plugin.json'), 'utf8'))
const openai = plugin.extensions?.['com.openai'] ?? {}
const ui = openai.interface ?? {}

if (plugin.version !== claudePlugin.version) {
  fail(`version ${plugin.version} differs from .claude-plugin/plugin.json (${claudePlugin.version})`)
}

const maxLength = { displayName: 30, shortDescription: 30, longDescription: 4000 }
for (const [field, max] of Object.entries(maxLength)) {
  if (!ui[field]) fail(`interface.${field} is missing`)
  else if (ui[field].length > max) fail(`interface.${field} is ${ui[field].length} characters (max ${max})`)
}
const prompts = [ui.defaultPrompt ?? []].flat()
if (prompts.length > 3) fail(`interface.defaultPrompt has ${prompts.length} prompts (max 3)`)
for (const prompt of prompts) if (prompt.length > 128) fail(`defaultPrompt over 128 characters: ${prompt}`)
for (const field of ['websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL']) {
  if (!/^https:\/\/[^\s@]+$/.test(ui[field] ?? '')) fail(`interface.${field} must be an https URL`)
}
for (const field of ['logo', 'composerIcon']) {
  if (!ui[field]?.startsWith('./')) fail(`interface.${field} must be a ./ path`)
  else if (!fs.existsSync(path.join(chatgptDir, ui[field]))) fail(`interface.${field} file not found: ${ui[field]}`)
}

const cases = openai.review?.test_cases ?? {}
if ((cases.positive ?? []).length < 5) fail('review.test_cases.positive needs 5 cases')
if ((cases.negative ?? []).length < 3) fail('review.test_cases.negative needs 3 cases')
for (const testCase of cases.positive ?? []) {
  if (!testCase.tools_triggered?.length || !testCase.expected_behavior) fail(`positive case needs tools_triggered and expected_behavior: ${testCase.prompt}`)
}
const readable = fs.readFileSync(path.join(chatgptDir, 'review', 'test-cases.md'), 'utf8')
for (const testCase of [...(cases.positive ?? []), ...(cases.negative ?? [])]) {
  if (!readable.includes(testCase.prompt)) fail(`test case missing from chatgpt/review/test-cases.md: ${testCase.prompt}`)
}

const demo = openai.review?.demo_recording_url ?? ''
const warnings = []
if (!demo.startsWith('https://')) warnings.push('review.demo_recording_url is still a placeholder: the portal will refuse the package until it is a real https URL.')

for (const [name, server] of Object.entries(mcp.mcpServers ?? {})) {
  const auth = server.extensions?.['com.openai']?.auth
  if (auth?.type !== 'oauth' || auth?.client?.mode !== 'dcr') fail(`mcp server ${name}: auth must be oauth with client.mode dcr`)
  for (const field of ['authorizationUrl', 'tokenUrl', 'registrationUrl']) {
    if (!(auth?.[field] ?? '').startsWith('https://')) fail(`mcp server ${name}: ${field} must be an https URL`)
  }
  if (server.headers && Object.keys(server.headers).length > 0) fail(`mcp server ${name}: headers are not allowed`)
}

if (errors.length > 0) {
  console.error(errors.map((error) => `ERROR ${error}`).join('\n'))
  process.exit(1)
}

fs.rmSync(outRoot, { recursive: true, force: true })
fs.mkdirSync(outDir, { recursive: true })
for (const name of ['plugin.json', 'mcp.json']) fs.copyFileSync(path.join(chatgptDir, name), path.join(outDir, name))
fs.cpSync(path.join(chatgptDir, 'assets'), path.join(outDir, 'assets'), { recursive: true })
fs.cpSync(path.join(root, 'skills'), path.join(outDir, 'skills'), { recursive: true })
fs.copyFileSync(path.join(root, 'LICENSE'), path.join(outDir, 'LICENSE'))

const zipPath = path.join(outRoot, `rankinai-chatgpt-${plugin.version}.zip`)
// On Windows use the system bsdtar, which writes ZIP; a Git Bash GNU tar on PATH cannot.
const tar =
  process.platform === 'win32' ? path.join(process.env.SystemRoot ?? 'C:\\Windows', 'System32', 'tar.exe') : 'tar'
try {
  execFileSync(tar, ['-a', '-c', '-f', zipPath, '-C', outDir, '.'], { stdio: 'pipe' })
  console.log(`Built ${path.relative(root, outDir)} and ${path.relative(root, zipPath)}`)
} catch {
  console.log(`Built ${path.relative(root, outDir)}. Could not write a ZIP with tar; zip the folder's contents by hand.`)
}
for (const warning of warnings) console.log(`WARN ${warning}`)
