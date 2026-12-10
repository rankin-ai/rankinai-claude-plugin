#!/usr/bin/env node
// Copies the shared references into every skill, or checks that the copies match.
//
// Each skill has to be self-contained once installed (Claude and ChatGPT load a skill
// folder on its own), so the six shared references live in every
// skills/<name>/references/ folder. shared/references/ is the only place to edit them.
//
//   node tools/sync-shared.mjs          copy shared/references/*.md into every skill
//   node tools/sync-shared.mjs --check  exit 1 if any skill's copy is missing or differs
//
// No dependencies; Node 18 or later.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const sharedDir = path.join(root, 'shared', 'references')
const skillsDir = path.join(root, 'skills')
const check = process.argv.includes('--check')

const sharedFiles = fs.readdirSync(sharedDir).filter((name) => name.endsWith('.md'))
const skills = fs
  .readdirSync(skillsDir, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => entry.name)

if (sharedFiles.length === 0 || skills.length === 0) {
  console.error('Nothing to sync: shared/references or skills/ is empty.')
  process.exit(1)
}

const problems = []
let copied = 0
for (const skill of skills) {
  const targetDir = path.join(skillsDir, skill, 'references')
  for (const name of sharedFiles) {
    const source = fs.readFileSync(path.join(sharedDir, name))
    const target = path.join(targetDir, name)
    const current = fs.existsSync(target) ? fs.readFileSync(target) : null
    if (current && current.equals(source)) continue
    if (check) {
      problems.push(`${path.relative(root, target)} ${current ? 'differs from' : 'is missing; copy'} shared/references/${name}`)
      continue
    }
    fs.mkdirSync(targetDir, { recursive: true })
    fs.writeFileSync(target, source)
    copied += 1
  }
}

if (check) {
  if (problems.length > 0) {
    console.error(problems.join('\n'))
    console.error(`\n${problems.length} shared reference copies are out of date. Run: node tools/sync-shared.mjs`)
    process.exit(1)
  }
  console.log(`OK: ${sharedFiles.length} shared references match in all ${skills.length} skills.`)
} else {
  console.log(`Copied ${copied} file(s); ${sharedFiles.length} shared references x ${skills.length} skills are in sync.`)
}
