// FTB Stuff & Things ships hammers, but no sluice or crook recipes outside its own dev setup, so a sluice
// does nothing until a pack adds some. These are meant to help the first hours, not replace mining.
//
// Chance is per item put in, with a Cloth Mesh. Better meshes multiply it (see MESHES).
// `from` limits a drop to that mesh and better ones.

const MESHES = { cloth: 1, iron: 1.25, gold: 1.5, diamond: 2, blazing: 2 }
const WATER_PER_ITEM = 100 // mB

const SLUICE = {
  'minecraft:gravel': [
    { id: 'minecraft:coal', chance: 0.12 },
    { id: 'minecraft:raw_copper', chance: 0.12 },
    { id: 'minecraft:raw_iron', chance: 0.10 },
    { id: 'create:raw_zinc', chance: 0.08 }
  ],
  'minecraft:sand': [
    { id: 'minecraft:redstone', chance: 0.10 },
    { id: 'mekanism:raw_tin', chance: 0.06 },
    { id: 'minecraft:raw_gold', chance: 0.05 },
    { id: 'mekanism:raw_osmium', chance: 0.04 },
    { id: 'mekanism:raw_lead', chance: 0.04 }
  ],
  'ftbstuff:dust': [
    { id: 'minecraft:lapis_lazuli', chance: 0.08 },
    { id: 'minecraft:quartz', chance: 0.08 },
    { id: 'minecraft:diamond', chance: 0.01, from: 'gold' }
  ]
}

const CROOK = [
  { name: 'leaves', input: { tag: 'minecraft:leaves' }, drops: [
    { id: 'minecraft:oak_sapling', chance: 0.10 },
    { id: 'minecraft:apple', chance: 0.05 },
    { id: 'minecraft:string', chance: 0.10 }
  ] },
  { name: 'short_grass', input: { item: 'minecraft:short_grass' }, drops: [
    { id: 'minecraft:string', chance: 0.15 },
    { id: 'minecraft:wheat_seeds', chance: 0.15 }
  ] }
]

ServerEvents.recipes(event => {
  const order = Object.keys(MESHES)
  const result = (id, chance) => ({ chance: Math.round(chance * 10000) / 10000, item: { count: 1, id: id } })

  Object.keys(SLUICE).forEach(input => {
    order.forEach(mesh => {
      const results = SLUICE[input]
        .filter(d => !d.from || order.indexOf(mesh) >= order.indexOf(d.from))
        .map(d => result(d.id, d.chance * MESHES[mesh]))
      event.custom({
        type: 'ftbstuff:sluice',
        fluid: { amount: WATER_PER_ITEM, fluid: 'minecraft:water' },
        input: { item: input },
        mesh_types: [mesh],
        results: results
      }).id('friends:sluice/' + input.split(':')[1] + '_' + mesh)
    })
  })

  CROOK.forEach(c => {
    event.custom({
      type: 'ftbstuff:crook',
      input: c.input,
      max: 1,
      replace_drops: false,
      results: c.drops.map(d => result(d.id, d.chance))
    }).id('friends:crook/' + c.name)
  })
})
