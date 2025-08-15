<script>
  import { onMount } from 'svelte'
  
  export let selectedTool = 'select'
  export let selectedSurface = null
  export let selectedItem = null
  export let gridSize = 20
  export let width = 800
  export let height = 600
  
  let canvas
  let ctx
  let placedItems = []
  let isDragging = false
  let dragStart = { x: 0, y: 0 }
  let dragEnd = { x: 0, y: 0 }
  
  onMount(() => {
    ctx = canvas.getContext('2d')
    drawGrid()
  })
  
  function drawGrid() {
    if (!ctx) return
    
    ctx.clearRect(0, 0, width, height)
    
    // Set grid style
    ctx.strokeStyle = '#30363d'
    ctx.lineWidth = 0.5
    
    // Draw vertical lines
    for (let x = 0; x <= width; x += gridSize) {
      ctx.beginPath()
      ctx.moveTo(x, 0)
      ctx.lineTo(x, height)
      ctx.stroke()
    }
    
    // Draw horizontal lines
    for (let y = 0; y <= height; y += gridSize) {
      ctx.beginPath()
      ctx.moveTo(0, y)
      ctx.lineTo(width, y)
      ctx.stroke()
    }
    
    // Redraw placed items
    drawPlacedItems()
  }
  
  function drawPlacedItems() {
    placedItems.forEach(item => {
      if (item.type === 'surface') {
        drawSurface(item)
      } else if (item.type === 'item') {
        drawItem(item)
      }
    })
  }
  
  function drawSurface(surface) {
    ctx.fillStyle = surface.color + '80' // Add transparency
    ctx.fillRect(surface.x, surface.y, surface.width, surface.height)
    
    ctx.strokeStyle = surface.color
    ctx.lineWidth = 2
    ctx.strokeRect(surface.x, surface.y, surface.width, surface.height)
    
    // Label
    ctx.fillStyle = '#f0f6fc'
    ctx.font = '12px Arial'
    ctx.textAlign = 'center'
    ctx.fillText(surface.name, surface.x + surface.width / 2, surface.y + surface.height / 2)
  }
  
  function drawItem(item) {
    const centerX = item.x + gridSize / 2
    const centerY = item.y + gridSize / 2
    
    // Draw icon background
    ctx.fillStyle = '#21262d'
    ctx.fillRect(item.x, item.y, gridSize, gridSize)
    
    ctx.strokeStyle = '#8b949e'
    ctx.strokeRect(item.x, item.y, gridSize, gridSize)
    
    // Draw icon
    ctx.font = '16px Arial'
    ctx.textAlign = 'center'
    ctx.fillStyle = '#f0f6fc'
    ctx.fillText(item.icon, centerX, centerY + 4)
  }
  
  function snapToGrid(coord) {
    return Math.floor(coord / gridSize) * gridSize
  }
  
  function handleMouseDown(event) {
    const rect = canvas.getBoundingClientRect()
    const x = event.clientX - rect.left
    const y = event.clientY - rect.top
    
    dragStart = { x: snapToGrid(x), y: snapToGrid(y) }
    
    if (selectedTool === 'surface' && selectedSurface) {
      isDragging = true
    } else if (selectedTool === 'item' && selectedItem) {
      // Place item immediately
      placeItem(dragStart.x, dragStart.y)
    }
  }
  
  function handleMouseMove(event) {
    if (!isDragging) return
    
    const rect = canvas.getBoundingClientRect()
    const x = event.clientX - rect.left
    const y = event.clientY - rect.top
    
    dragEnd = { x: snapToGrid(x), y: snapToGrid(y) }
    
    // Redraw grid and show preview
    drawGrid()
    
    if (selectedTool === 'surface' && selectedSurface) {
      drawSurfacePreview()
    }
  }
  
  function handleMouseUp() {
    if (isDragging && selectedTool === 'surface' && selectedSurface) {
      placeSurface()
    }
    isDragging = false
  }
  
  function drawSurfacePreview() {
    const x = Math.min(dragStart.x, dragEnd.x)
    const y = Math.min(dragStart.y, dragEnd.y)
    const w = Math.abs(dragEnd.x - dragStart.x) || gridSize
    const h = Math.abs(dragEnd.y - dragStart.y) || gridSize
    
    ctx.fillStyle = selectedSurface.color + '40'
    ctx.fillRect(x, y, w, h)
    
    ctx.strokeStyle = selectedSurface.color
    ctx.lineWidth = 2
    ctx.setLineDash([5, 5])
    ctx.strokeRect(x, y, w, h)
    ctx.setLineDash([])
  }
  
  function placeSurface() {
    const x = Math.min(dragStart.x, dragEnd.x)
    const y = Math.min(dragStart.y, dragEnd.y)
    const w = Math.abs(dragEnd.x - dragStart.x) || gridSize
    const h = Math.abs(dragEnd.y - dragStart.y) || gridSize
    
    placedItems.push({
      type: 'surface',
      id: Date.now(),
      x, y, width: w, height: h,
      name: selectedSurface.name,
      color: selectedSurface.color
    })
    
    drawGrid()
  }
  
  function placeItem(x, y) {
    placedItems.push({
      type: 'item',
      id: Date.now(),
      x, y,
      name: selectedItem.name,
      icon: selectedItem.icon
    })
    
    drawGrid()
  }
  
  $: if (ctx) {
    drawGrid()
  }
</script>

<canvas
  bind:this={canvas}
  {width}
  {height}
  class="grid-canvas"
  on:mousedown={handleMouseDown}
  on:mousemove={handleMouseMove}
  on:mouseup={handleMouseUp}
></canvas>