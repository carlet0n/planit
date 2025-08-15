<script>
  import { createEventDispatcher } from 'svelte'
  
  export let selectedTool = 'select'
  export let selectedSurface = null
  export let selectedItem = null
  
  const dispatch = createEventDispatcher()
  
  const surfaces = [
    { id: 'yard', name: 'Yard', color: '#2d5016' },
    { id: 'deck', name: 'Deck', color: '#8b6914' },
    { id: 'patio', name: 'Patio', color: '#6b7280' },
    { id: 'garden', name: 'Garden', color: '#166534' },
    { id: 'walkway', name: 'Walkway', color: '#525252' }
  ]
  
  const items = [
    { id: 'tree', name: 'Tree', icon: '🌳' },
    { id: 'plant', name: 'Plant', icon: '🌱' },
    { id: 'flower', name: 'Flower', icon: '🌸' },
    { id: 'shrub', name: 'Shrub', icon: '🌿' },
    { id: 'grill', name: 'Grill', icon: '🔥' },
    { id: 'furniture', name: 'Furniture', icon: '🪑' }
  ]
  
  function selectTool(tool, surface = null, item = null) {
    selectedTool = tool
    selectedSurface = surface
    selectedItem = item
    dispatch('toolChange', { tool, surface, item })
  }
</script>

<div class="toolbar">
  <div class="tool-section">
    <button 
      class:active={selectedTool === 'select'} 
      on:click={() => selectTool('select')}
    >
      Select
    </button>
    <button 
      class:active={selectedTool === 'dimensions'} 
      on:click={() => selectTool('dimensions')}
    >
      Set Dimensions
    </button>
  </div>
  
  <div class="tool-section">
    <span>Surfaces:</span>
    {#each surfaces as surface}
      <button 
        class:active={selectedTool === 'surface' && selectedSurface?.id === surface.id}
        on:click={() => selectTool('surface', surface)}
        style="border-left: 4px solid {surface.color}"
      >
        {surface.name}
      </button>
    {/each}
  </div>
  
  <div class="tool-section">
    <span>Items:</span>
    {#each items as item}
      <button 
        class:active={selectedTool === 'item' && selectedItem?.id === item.id}
        on:click={() => selectTool('item', null, item)}
      >
        {item.icon} {item.name}
      </button>
    {/each}
  </div>
</div>