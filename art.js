const slider = document.querySelector('input')
const readout = document.querySelector('output')
function draw() {
  const value = slider.valueAsNumber
  readout.value = String(value)
  document.querySelectorAll('.shadow').forEach((moon, i) => {
    moon.setAttribute('cx', 22 * Math.sin(i * Math.PI / 12 + value * Math.PI / 50))
  })
}
slider.oninput = draw
draw()
