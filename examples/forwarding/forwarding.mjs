import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

export function parseIPv4(address) {
  if (typeof address !== 'string') throw new TypeError('Expected an IPv4 string')
  const octets = address.split('.')
  if (octets.length !== 4 || octets.some(x => !/^(0|[1-9][0-9]{0,2})$/.test(x) || Number(x) > 255)) {
    throw new RangeError(`Invalid IPv4 address: ${address}`)
  }
  return octets.reduce((value, octet) => value * 256 + Number(octet), 0)
}

export function compileRoutes(entries) {
  if (!Array.isArray(entries)) throw new TypeError('Expected an array of routes')
  const seen = new Set()
  return entries.map((entry, i) => {
    if (!entry || typeof entry.prefix !== 'string' || typeof entry.via !== 'string' || !entry.via.trim()) {
      throw new TypeError(`Route ${i + 1}: expected prefix and via`)
    }
    const parts = entry.prefix.split('/')
    if (parts.length !== 2 || !/^(0|[1-9][0-9]?)$/.test(parts[1]) || Number(parts[1]) > 32) {
      throw new RangeError(`Invalid CIDR prefix: ${entry.prefix}`)
    }
    const length = Number(parts[1])
    const network = parseIPv4(parts[0])
    const blockSize = 2 ** (32 - length)
    if (network % blockSize !== 0) throw new RangeError(`Host bits are set: ${entry.prefix}`)
    if (seen.has(entry.prefix)) throw new RangeError(`Duplicate installed prefix: ${entry.prefix}`)
    seen.add(entry.prefix)
    return Object.freeze({ prefix: entry.prefix, via: entry.via, length, network, blockSize })
  }).sort((a, b) => b.length - a.length)
}

export function lookup(routes, address) {
  const destination = parseIPv4(address)
  const match = routes.find(route =>
    destination >= route.network && destination < route.network + route.blockSize
  )
  return match ? { prefix: match.prefix, via: match.via } : null
}

function main(args) {
  if (args.length < 2) {
    console.error('Usage: node forwarding.mjs ROUTES.json IPv4_ADDRESS [IPv4_ADDRESS ...]')
    return 2
  }
  try {
    const [file, ...addresses] = args
    const routes = compileRoutes(JSON.parse(readFileSync(file, 'utf8')))
    const results = addresses.map(address => ({ address, route: lookup(routes, address) }))
    console.log(JSON.stringify(results, null, 2))
    return 0
  } catch (error) {
    console.error(error.message)
    return 2
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  process.exitCode = main(process.argv.slice(2))
}
