<script>
  import GridCanvas from './lib/GridCanvas.svelte'
  import Toolbar from './lib/Toolbar.svelte'
  
  let selectedTool = 'select'
  let selectedSurface = null
  let selectedItem = null
  let gridSize = 20
  let canvasWidth = 800
  let canvasHeight = 600
  
  function handleToolChange(event) {
    selectedTool = event.detail.tool
    selectedSurface = event.detail.surface
    selectedItem = event.detail.item
  }
</script>

<main>
  <Toolbar 
    {selectedTool} 
    {selectedSurface} 
    {selectedItem}
    on:toolChange={handleToolChange}
  />
  
  <div class="canvas-container">
    <GridCanvas 
      {selectedTool}
      {selectedSurface}
      {selectedItem}
      {gridSize}
      width={canvasWidth}
      height={canvasHeight}
    />
  </div>
</main>

<style>
  main {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
  }
</style>