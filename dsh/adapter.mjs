import { createHash } from 'node:crypto'
import { lstatSync, readFileSync, readdirSync, realpathSync } from 'node:fs'
import { isAbsolute, join, relative, sep } from 'node:path'
import { fileURLToPath } from 'node:url'

export const inject = ['skills']

const packageRoot = fileURLToPath(new URL('..', import.meta.url))
const skillId = /^[a-z0-9]+(?:-[a-z0-9]+)*$/
const digestPattern = /^[a-f0-9]{64}$/

function fail(message) {
  throw new Error(`DevOrch skill integrity: ${message}`)
}

function checkedEntry(root, path) {
  const entry = lstatSync(path)
  if (entry.isSymbolicLink()) fail(`link not allowed: ${path}`)
  // Use native resolution: Node's JS fallback can miss Windows junctions.
  const resolved = realpathSync.native(path)
  const rel = relative(root, resolved)
  if (resolved !== path || !rel || isAbsolute(rel) || rel === '..' || rel.startsWith(`..${sep}`)) {
    fail(`non-canonical or escaping path: ${path}`)
  }
  return entry
}

function readInventory(root) {
  const adapterDir = join(root, 'dsh')
  const inventoryPath = join(adapterDir, 'skills-integrity.json')
  if (!checkedEntry(root, adapterDir).isDirectory() || !checkedEntry(root, inventoryPath).isFile()) {
    fail('expected a regular dsh/skills-integrity.json file')
  }
  const inventory = JSON.parse(readFileSync(inventoryPath, 'utf8'))
  if (!inventory || typeof inventory !== 'object' || Array.isArray(inventory)) {
    fail('expected a JSON object mapping skill-relative paths to SHA-256 digests')
  }

  const files = new Map()
  const directories = new Set()
  const ids = new Set()
  for (const [path, digest] of Object.entries(inventory)) {
    const parts = path.split('/')
    if (parts.length < 2 || !skillId.test(parts[0]) || parts.some((part) =>
      !part || part === '.' || part === '..' || /[\\:*?"<>|\u0000-\u001f]/u.test(part) || /[. ]$/u.test(part)
    )) fail(`invalid inventory path: ${JSON.stringify(path)}`)
    if (typeof digest !== 'string' || !digestPattern.test(digest)) fail(`invalid SHA-256: ${path}`)
    files.set(path, digest)
    for (let i = 1; i < parts.length; i++) directories.add(parts.slice(0, i).join('/'))
    if (parts.length === 2 && parts[1] === 'SKILL.md') ids.add(parts[0])
  }
  if (ids.size !== 26 || [...directories].some((dir) => !ids.has(dir.split('/')[0]) || files.has(dir))) {
    fail('expected exactly 26 skill directories with direct SKILL.md entrypoints')
  }
  return { files, directories }
}

export function resolveProviderConfig(root = packageRoot) {
  if (!isAbsolute(root)) fail('expected an absolute package root')
  root = realpathSync.native(root)
  const skills = join(root, 'skills')
  if (!checkedEntry(root, skills).isDirectory()) fail('expected a skills directory')
  const { files, directories } = readInventory(root)

  function scan(dir, prefix = '') {
    for (const name of readdirSync(dir)) {
      const path = join(dir, name)
      const key = prefix + name
      const entry = checkedEntry(skills, path)
      if (entry.isDirectory() && directories.delete(key)) {
        scan(path, `${key}/`)
      } else if (entry.isFile() && files.has(key)) {
        if (createHash('sha256').update(readFileSync(path)).digest('hex') !== files.get(key)) {
          fail(`SHA-256 mismatch: ${key}`)
        }
        files.delete(key)
      } else {
        fail(`unexpected entry: ${key}`)
      }
    }
  }
  scan(skills)
  if (files.size || directories.size) fail(`missing entry: ${files.keys().next().value ?? directories.values().next().value}`)

  return {
    providerName: 'devorch-filesystem',
    includeDefaultRoots: false,
    customSkillDirs: [skills],
    watch: false,
  }
}

export async function apply(ctx) {
  const config = resolveProviderConfig()
  const filesystem = await import('@deepseek-ai/dsh-skill-filesystem')
  if (typeof filesystem.apply !== 'function') fail('host filesystem provider does not export apply')
  ctx.plugin(filesystem, config)
}
