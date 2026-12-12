// 3D-сцена первого экрана: хромовая R, зелёная стеклянная лента, серверы, ноутбук с растущим графиком, щит, база.
// Всё строится кодом (без картинок и чужих загрузок). three.js r170, свой файл.
import * as THREE from './three.module.min.js'

const box = document.getElementById('scene')
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
const small = innerWidth < 900

let renderer
try {
  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' })
} catch (e) { throw e }
renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5))
renderer.outputColorSpace = THREE.SRGBColorSpace
renderer.toneMapping = THREE.ACESFilmicToneMapping
renderer.toneMappingExposure = 1.05
renderer.shadowMap.enabled = !small
renderer.shadowMap.type = THREE.PCFSoftShadowMap
box.appendChild(renderer.domElement)

const scene = new THREE.Scene()
const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100)

/* ── окружение для отражений: светлое небо, белые софтбоксы, зелёная панель ── */
{
  const env = new THREE.Scene()
  const sky = new THREE.SphereGeometry(20, 32, 16)
  const col = [], c = new THREE.Color(), pos = sky.attributes.position
  for (let i = 0; i < pos.count; i++) {
    const y = pos.getY(i) / 20
    if (y > 0) c.set('#ffffff').lerp(new THREE.Color('#dfe6e4'), 1 - y)
    else c.set('#dfe6e4').lerp(new THREE.Color('#5f6865'), Math.min(1, -y * 2.2))
    col.push(c.r, c.g, c.b)
  }
  sky.setAttribute('color', new THREE.Float32BufferAttribute(col, 3))
  env.add(new THREE.Mesh(sky, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide })))
  const panel = (w, h, color, k, x, y, z) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(k), side: THREE.DoubleSide }))
    m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m)
  }
  panel(10, 3, '#ffffff', 6, 0, 12, 4)
  panel(4, 8, '#ffffff', 4, 12, 3, 6)
  panel(4, 8, '#ffffff', 2.5, -12, 2, 4)
  panel(6, 2, '#5cff6e', 2.2, -6, -1, -10)
  panel(3, 6, '#7dff7a', 1.6, 10, -2, -6)
  const pm = new THREE.PMREMGenerator(renderer)
  scene.environment = pm.fromScene(env, 0.035).texture
  pm.dispose()
}

const sun = new THREE.DirectionalLight('#fff6ea', 1.6)
sun.position.set(4, 9, 6)
sun.castShadow = true
sun.shadow.mapSize.set(1024, 1024)
Object.assign(sun.shadow.camera, { left: -6, right: 6, top: 6, bottom: -4, near: 1, far: 25 })
sun.shadow.radius = 6
sun.shadow.bias = -0.0005
scene.add(sun, new THREE.HemisphereLight('#ffffff', '#c9d2cf', 0.55))

const world = new THREE.Group()
scene.add(world)

/* ── материалы ── */
function noiseTex(base, spread, size = 256) {
  const cv = document.createElement('canvas'); cv.width = cv.height = size
  const g = cv.getContext('2d'), img = g.createImageData(size, size)
  for (let i = 0; i < img.data.length; i += 4) {
    const v = base + (Math.random() - .5) * spread + (Math.random() < .015 ? -40 : 0)
    img.data[i] = v; img.data[i + 1] = v + 1; img.data[i + 2] = v; img.data[i + 3] = 255
  }
  g.putImageData(img, 0, 0)
  const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace
  return t
}
const concTex = noiseTex(214, 26); concTex.repeat.set(2, 2)
const concrete = new THREE.MeshStandardMaterial({ color: '#e4e6e4', map: concTex, roughness: .93, metalness: 0, envMapIntensity: .7 })
const chrome = new THREE.MeshPhysicalMaterial({ color: '#e3e7ea', metalness: 1, roughness: .16, clearcoat: .5, clearcoatRoughness: .12, envMapIntensity: 1.25 })
const darkMetal = new THREE.MeshStandardMaterial({ color: '#1b2024', metalness: .65, roughness: .32 })
const silver = new THREE.MeshStandardMaterial({ color: '#cfd4d8', metalness: .9, roughness: .28 })
const glowGreen = c => new THREE.MeshBasicMaterial({ color: new THREE.Color(c), toneMapped: false })

const add = (geo, mat, x, y, z, o = {}) => {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z)
  if (o.ry) m.rotation.y = o.ry
  if (o.rx) m.rotation.x = o.rx
  m.castShadow = o.cast !== false; m.receiveShadow = true
  ;(o.parent || world).add(m); return m
}

/* ── подиум из бетонных блоков ── */
add(new THREE.BoxGeometry(7.4, .32, 3.6), concrete, 0, -1.26, 0)
add(new THREE.BoxGeometry(3.9, .42, 2.4), concrete, .15, -0.89, -.1)
add(new THREE.BoxGeometry(1.5, .75, 1.4), concrete, 2.55, -0.72, -.35)
add(new THREE.BoxGeometry(1.9, .22, 1.3), concrete, -1.75, -0.99, .95)

// мягкая тень на «полу»
{
  const cv = document.createElement('canvas'); cv.width = cv.height = 128
  const g = cv.getContext('2d'), gr = g.createRadialGradient(64, 64, 4, 64, 64, 64)
  gr.addColorStop(0, 'rgba(30,40,35,.38)'); gr.addColorStop(1, 'rgba(30,40,35,0)')
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128)
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(11, 5.4), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false }))
  sh.rotation.x = -Math.PI / 2; sh.position.y = -1.42; world.add(sh)
}

/* ── буква R ── */
const R = new THREE.Group()
{
  const ex = { depth: .42, bevelEnabled: true, bevelThickness: .045, bevelSize: .035, bevelSegments: 5, curveSegments: 40 }
  const poly = pts => { const s = new THREE.Shape(); s.moveTo(...pts[0]); pts.slice(1).forEach(p => s.lineTo(...p)); s.closePath(); return s }
  const stem = poly([[-1, -1], [-.6, -1], [.02, 1], [-.38, 1]])
  const leg = poly([[-.04, -.12], [.36, -.12], [1, -1], [.58, -1]])
  const bowl = new THREE.Shape()
  bowl.moveTo(-.3, 1); bowl.lineTo(.38, 1)
  bowl.absarc(.38, .44, .56, Math.PI / 2, -Math.PI / 2, true)
  bowl.lineTo(-.2, -.12); bowl.lineTo(-.12, .2); bowl.lineTo(.38, .2)
  bowl.absarc(.38, .44, .24, -Math.PI / 2, Math.PI / 2, false)
  bowl.lineTo(-.22, .68); bowl.closePath()
  for (const s of [stem, bowl, leg]) {
    const g = new THREE.ExtrudeGeometry(s, ex); g.translate(0, 0, -.21)
    const m = new THREE.Mesh(g, chrome); m.castShadow = m.receiveShadow = true; R.add(m)
  }
  R.scale.setScalar(1.55)
  R.position.set(.15, .9, -.15)
  R.rotation.y = -.32
  world.add(R)
}

/* ── серверные стойки со светодиодами ── */
const leds = []
{
  const rack = new THREE.Group(); rack.position.set(-2.85, 0, -1.05); rack.rotation.y = .32; world.add(rack)
  const rows = 22, cols = 5, cnt = rows * cols * 2
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(.07, .022, .01), glowGreen('#ffffff'), cnt)
  const m4 = new THREE.Matrix4()
  let k = 0
  for (const dx of [-.47, .47]) {
    add(new THREE.BoxGeometry(.9, 2.95, .9), darkMetal, dx, .33, 0, { parent: rack })
    for (let r = 0; r < rows; r++) {
      add(new THREE.BoxGeometry(.78, .012, .02), silver, dx, -1.0 + r * .12 + .05, .455, { parent: rack, cast: false })
      for (let c = 0; c < cols; c++) {
        m4.makeTranslation(dx - .3 + c * .12, -1.0 + r * .12, .46); im.setMatrixAt(k, m4)
        im.setColorAt(k, new THREE.Color('#2dff4a')); leds.push(k++)
      }
    }
  }
  im.instanceMatrix.needsUpdate = true
  rack.add(im)
  rack.userData.im = im
  world.userData.rack = rack
  // стеклянная панель перед стойками
  add(new THREE.BoxGeometry(1.2, 2.5, .03), new THREE.MeshPhysicalMaterial({ color: '#d8efe7', roughness: .03, metalness: 0, transparent: true, opacity: .16, envMapIntensity: 1.4, depthWrite: false }), .55, .15, .75, { parent: rack, ry: -.25, cast: false })
}

/* ── ноутбук с растущим графиком ── */
const screenCv = document.createElement('canvas'); screenCv.width = 640; screenCv.height = 400
const screenTex = new THREE.CanvasTexture(screenCv); screenTex.colorSpace = THREE.SRGBColorSpace; screenTex.anisotropy = 4
function drawScreen(p) {
  const g = screenCv.getContext('2d'), W = 640, H = 400
  g.fillStyle = '#0c1411'; g.fillRect(0, 0, W, H)
  g.fillStyle = '#16221d'; g.fillRect(0, 0, W, 34)
  ;['#ff5f57', '#febc2e', '#28c840'].forEach((c, i) => { g.fillStyle = c; g.beginPath(); g.arc(20 + i * 18, 17, 5, 0, 7); g.fill() })
  g.fillStyle = '#1d2c26'; for (let i = 0; i < 9; i++) g.fillRect(20, 54 + i * 20, 60 + ((i * 53) % 90), 7)
  g.fillStyle = '#2b7a3c'; for (let i = 0; i < 9; i += 2) g.fillRect(20, 54 + i * 20, 24, 7)
  // график
  const x0 = 200, y0 = 360, w = 410, h = 290, n = 24
  const val = i => .1 + .78 * (i / (n - 1)) ** 1.6 + Math.sin(i * 1.7) * .045
  g.strokeStyle = 'rgba(80,140,100,.18)'; g.lineWidth = 1
  for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(x0, y0 - i * h / 4); g.lineTo(x0 + w, y0 - i * h / 4); g.stroke() }
  const last = Math.max(1, Math.floor(p * (n - 1)))
  const pts = []; for (let i = 0; i <= last; i++) pts.push([x0 + i * w / (n - 1), y0 - val(i) * h])
  // столбики
  for (let i = 0; i <= last; i += 2) { g.fillStyle = 'rgba(70,200,90,.22)'; g.fillRect(pts[i][0] - 6, pts[i][1] + 14, 12, y0 - pts[i][1] - 14) }
  const gr = g.createLinearGradient(0, y0 - h, 0, y0); gr.addColorStop(0, 'rgba(90,255,110,.45)'); gr.addColorStop(1, 'rgba(90,255,110,0)')
  g.fillStyle = gr; g.beginPath(); g.moveTo(pts[0][0], y0); pts.forEach(p2 => g.lineTo(...p2)); g.lineTo(pts.at(-1)[0], y0); g.fill()
  g.strokeStyle = '#59ff6c'; g.lineWidth = 4; g.lineJoin = 'round'; g.shadowColor = '#59ff6c'; g.shadowBlur = 12
  g.beginPath(); pts.forEach((p2, i) => i ? g.lineTo(...p2) : g.moveTo(...p2)); g.stroke(); g.shadowBlur = 0
  const [lx, ly] = pts.at(-1); g.fillStyle = '#d9ffde'; g.beginPath(); g.arc(lx, ly, 6, 0, 7); g.fill()
  // стрелка вверх в конце
  if (p > .96) { g.fillStyle = '#59ff6c'; g.beginPath(); g.moveTo(lx + 14, ly - 4); g.lineTo(lx - 2, ly - 22); g.lineTo(lx + 22, ly - 26); g.fill() }
  screenTex.needsUpdate = true
}
drawScreen(1)
{
  const lap = new THREE.Group(); lap.position.set(-1.75, -0.86, .95); lap.rotation.y = .42; world.add(lap)
  add(new THREE.BoxGeometry(1.55, .05, 1.0), silver, 0, 0, 0, { parent: lap })
  add(new THREE.BoxGeometry(1.4, .006, .62), new THREE.MeshStandardMaterial({ color: '#2a2f33', roughness: .6 }), 0, .028, -.08, { parent: lap, cast: false })
  const lid = new THREE.Group(); lid.position.set(0, .03, -.5); lid.rotation.x = -.2; lap.add(lid)
  add(new THREE.BoxGeometry(1.55, 1.0, .04), silver, 0, .5, -.02, { parent: lid })
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(1.44, .9), new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false }))
  scr.position.set(0, .5, .002); lid.add(scr)
}

/* ── кубы со значками «</>» и облако ── */
function iconTex(kind) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 256
  const g = cv.getContext('2d'), base = concTex.image
  g.drawImage(base, 0, 0)
  g.strokeStyle = '#3cff58'; g.lineWidth = 13; g.lineCap = g.lineJoin = 'round'; g.shadowColor = '#3cff58'; g.shadowBlur = 22
  g.beginPath()
  if (kind === 'code') { g.moveTo(92, 82); g.lineTo(48, 128); g.lineTo(92, 174); g.moveTo(164, 82); g.lineTo(208, 128); g.lineTo(164, 174); g.moveTo(142, 70); g.lineTo(114, 186) }
  else { g.moveTo(70, 170); g.lineTo(186, 170); g.arc(182, 140, 30, Math.PI / 2, -Math.PI / 2.4, true); g.arc(132, 112, 42, -Math.PI / 8, Math.PI, true); g.arc(78, 138, 32, -Math.PI / 2, Math.PI / 2, true) }
  g.stroke(); g.stroke()
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t
}
{
  const face = k => new THREE.MeshStandardMaterial({ map: iconTex(k), roughness: .9, emissive: '#ffffff', emissiveMap: null, emissiveIntensity: 0 })
  const mats = k => [concrete, concrete, concrete, concrete, face(k), concrete]
  add(new THREE.BoxGeometry(.78, .78, .78), mats('code'), 1.15, -0.29, .95, { ry: -.25 })
  add(new THREE.BoxGeometry(.55, .55, .55), mats('cloud'), .25, -0.405, 1.3, { ry: .12 })
}

/* ── база данных: металлические диски с зелёными кольцами ── */
{
  const db = new THREE.Group(); db.position.set(2.05, -1.1, .9); world.add(db)
  for (let i = 0; i < 3; i++) {
    add(new THREE.CylinderGeometry(.36, .36, .24, 48), silver, 0, .14 + i * .29, 0, { parent: db })
    if (i < 2) add(new THREE.CylinderGeometry(.33, .33, .05, 48), glowGreen('#36e04a'), 0, .285 + i * .29, 0, { parent: db, cast: false })
  }
}

/* ── щит с галочкой ── */
const shield = new THREE.Group()
{
  const s = new THREE.Shape()
  s.moveTo(0, .62); s.lineTo(.5, .44); s.lineTo(.5, .04)
  s.quadraticCurveTo(.46, -.4, 0, -.64); s.quadraticCurveTo(-.46, -.4, -.5, .04); s.lineTo(-.5, .44); s.closePath()
  const g = new THREE.ExtrudeGeometry(s, { depth: .14, bevelEnabled: true, bevelThickness: .05, bevelSize: .045, bevelSegments: 4, curveSegments: 24 })
  g.translate(0, 0, -.07)
  const m = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ color: '#36b24a', metalness: .35, roughness: .14, clearcoat: 1, clearcoatRoughness: .05, emissive: '#0f4a19', emissiveIntensity: .5 }))
  m.castShadow = true; shield.add(m)
  const inner = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: .02, bevelEnabled: false }), new THREE.MeshPhysicalMaterial({ color: '#bff5c4', metalness: .2, roughness: .25, transparent: true, opacity: .35 }))
  inner.scale.setScalar(.8); inner.position.z = .13; shield.add(inner)
  const tick = new THREE.CatmullRomCurve3([new THREE.Vector3(-.22, .02, .2), new THREE.Vector3(-.06, -.15, .2), new THREE.Vector3(.25, .22, .2)], false, 'catmullrom', 0)
  shield.add(new THREE.Mesh(new THREE.TubeGeometry(tick, 24, .055, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffffff').multiplyScalar(1.4), toneMapped: false })))
  shield.position.set(2.55, .55, -.35); shield.rotation.y = -.42
  shield.scale.setScalar(1.15)
  world.add(shield)
}

/* ── деревья (низкополигональные кроны) ── */
{
  const leaf = [new THREE.MeshStandardMaterial({ color: '#3d8a3a', roughness: .8, flatShading: true }), new THREE.MeshStandardMaterial({ color: '#5aa84a', roughness: .8, flatShading: true })]
  const tree = (x, y, z, s) => {
    const t = new THREE.Group(); t.position.set(x, y, z); world.add(t)
    add(new THREE.CylinderGeometry(.03 * s, .05 * s, .5 * s, 6), new THREE.MeshStandardMaterial({ color: '#5b4a3a' }), 0, .25 * s, 0, { parent: t })
    ;[[0, .7, 0, .42], [.22, .55, .1, .3], [-.2, .58, -.05, .32], [0, .95, 0, .28]].forEach(([a, b, c, r], i) =>
      add(new THREE.IcosahedronGeometry(r * s, 1), leaf[i % 2], a * s, b * s, c * s, { parent: t }))
  }
  tree(-3.75, -1.1, -.25, 1.25); tree(-1.95, -1.1, -1.55, .9); tree(3.45, -1.1, -1.0, 1.1); tree(3.35, -1.1, .9, .7)
}

/* ── зелёная стеклянная лента вокруг R ── */
const ribbon = new THREE.Group(); world.add(ribbon)
let ribbonMap, curveC
{
  const N = 420, W = .62
  const P = t => new THREE.Vector3(3.35 * Math.cos(t), 1.05 + 1.05 * Math.cos(t) - .55 * Math.sin(t) + .18 * Math.sin(2 * t), 1.75 * Math.sin(t))
  const pos = [], uv = [], idx = [], e1 = [], e2 = [], center = []
  for (let i = 0; i <= N; i++) {
    const t = i / N * Math.PI * 2
    const p = P(t), T = P(t + .001).sub(P(t - .001)).normalize()
    const rad = new THREE.Vector3(p.x, 0, p.z).normalize()
    const nrm = rad.clone().sub(T.clone().multiplyScalar(rad.dot(T))).normalize()
    const bin = new THREE.Vector3().crossVectors(T, nrm).normalize()
    const a = .35 + .55 * Math.sin(t * 1 + 1.2)
    const w = bin.multiplyScalar(Math.cos(a)).add(nrm.multiplyScalar(Math.sin(a))).multiplyScalar(W / 2)
    const A = p.clone().add(w), B = p.clone().sub(w)
    pos.push(A.x, A.y, A.z, B.x, B.y, B.z); uv.push(i / N * 5, 0, i / N * 5, 1)
    e1.push(A); e2.push(B); center.push(p)
    if (i < N) { const k = i * 2; idx.push(k, k + 1, k + 2, k + 1, k + 3, k + 2) }
  }
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3))
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2))
  g.setIndex(idx); g.computeVertexNormals()
  // текстура ленты: светлые края, прозрачная середина, «бегущие» полосы света
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 64
  const c2 = cv.getContext('2d'), gv = c2.createLinearGradient(0, 0, 0, 64)
  gv.addColorStop(0, '#d9ffcf'); gv.addColorStop(.12, '#5fd65a'); gv.addColorStop(.5, '#2f9e3c'); gv.addColorStop(.88, '#5fd65a'); gv.addColorStop(1, '#d9ffcf')
  c2.fillStyle = gv; c2.fillRect(0, 0, 1024, 64)
  for (let i = 0; i < 7; i++) { const x = Math.random() * 1024, w = 40 + Math.random() * 160, gh = c2.createLinearGradient(x, 0, x + w, 0); gh.addColorStop(0, 'rgba(230,255,220,0)'); gh.addColorStop(.5, 'rgba(230,255,220,.55)'); gh.addColorStop(1, 'rgba(230,255,220,0)'); c2.fillStyle = gh; c2.fillRect(x, 6, w, 52) }
  ribbonMap = new THREE.CanvasTexture(cv); ribbonMap.wrapS = THREE.RepeatWrapping; ribbonMap.colorSpace = THREE.SRGBColorSpace
  const mat = new THREE.MeshPhysicalMaterial({ map: ribbonMap, color: '#c9ffc0', metalness: .05, roughness: .06, clearcoat: 1, clearcoatRoughness: .04, transparent: true, opacity: .5, side: THREE.DoubleSide, depthWrite: false, emissive: '#1d9a2c', emissiveIntensity: .28, envMapIntensity: 1.6 })
  const rm = new THREE.Mesh(g, mat); rm.renderOrder = 2; ribbon.add(rm)
  const edge = pts => new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.slice(0, -1), true), 600, .016, 6, true), glowGreen(new THREE.Color('#8dff6a').multiplyScalar(1.3)))
  ribbon.add(edge(e1), edge(e2))
  curveC = new THREE.CatmullRomCurve3(center.slice(0, -1), true)
}
// огоньки, бегущие по ленте
const sparks = []
{
  const cv = document.createElement('canvas'); cv.width = cv.height = 64
  const g = cv.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32)
  gr.addColorStop(0, 'rgba(240,255,230,1)'); gr.addColorStop(.25, 'rgba(120,255,110,.8)'); gr.addColorStop(1, 'rgba(60,255,80,0)')
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64)
  const tex = new THREE.CanvasTexture(cv)
  for (let i = 0; i < 4; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }))
    s.scale.setScalar(.5); s.userData.o = i / 4; ribbon.add(s); sparks.push(s)
  }
}

/* ── камера под размер блока ── */
const look = new THREE.Vector3(.1, .45, 0)
function resize() {
  const cv = renderer.domElement, w = cv.clientWidth || box.clientWidth, h = cv.clientHeight || box.clientHeight
  renderer.setSize(w, h, false)
  camera.aspect = w / h
  const t = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2))
  const halfW = w < 600 ? 4.25 : 4.55, halfH = 2.45
  camera.userData.dist = Math.max(halfH / t, halfW / (t * camera.aspect))
  camera.updateProjectionMatrix()
}
resize()
new ResizeObserver(resize).observe(box)

/* ── движение ── */
const mouse = { x: 0, y: 0, tx: 0, ty: 0 }
addEventListener('pointermove', e => { mouse.tx = e.clientX / innerWidth - .5; mouse.ty = e.clientY / innerHeight - .5 }, { passive: true })

let visible = true, running = false, last = performance.now(), T = 0, ledT = 0, scrT = 0
const clock0 = performance.now()
const im = world.userData.rack.userData.im, col = new THREE.Color()

let lastDraw = 0
function frame(now) {
  if (now - lastDraw < 31) { requestAnimationFrame(frame); return }  // ~30 кадров в секунду — меньше греет
  lastDraw = now
  const dt = Math.max(0, Math.min(.05, (now - last) / 1000)); last = now; T += dt
  const intro = Math.min(1, (now - clock0) / 1800), ease = 1 - (1 - intro) ** 3
  mouse.x += (mouse.tx - mouse.x) * .05; mouse.y += (mouse.ty - mouse.y) * .05

  world.rotation.y = -.12 + Math.sin(T * .22) * .07 + mouse.x * .16
  const d = camera.userData.dist * (1.12 - .12 * ease)
  camera.position.set(.5 + mouse.x * .6, 1.55 - mouse.y * .5, d)
  camera.lookAt(look)

  R.position.y = .9 + Math.sin(T * .9) * .03 - (1 - ease) * .35
  R.rotation.y = -.32 + Math.sin(T * .5) * .04
  shield.position.y = .55 + Math.sin(T * 1.1 + 1) * .05
  shield.rotation.y = -.42 + Math.sin(T * .7) * .08

  ribbonMap.offset.x -= dt * .06
  ribbon.children[0].material.opacity = .5 * ease
  sparks.forEach(s => s.position.copy(curveC.getPointAt(((s.userData.o + T * .045) % 1 + 1) % 1)))

  if ((ledT += dt) > .2) {
    ledT = 0
    for (let k = 0; k < 14; k++) {
      const i = leds[(Math.random() * leds.length) | 0], r = Math.random()
      im.setColorAt(i, col.set(r < .12 ? '#0f3a16' : r < .2 ? '#ffd24a' : '#2dff4a').multiplyScalar(r < .12 ? 1 : 1.5))
    }
    im.instanceColor.needsUpdate = true
  }
  if ((scrT += dt) > .16) { scrT = 0; drawScreen(Math.min(1, ((T % 7) / 5.2))) }

  renderer.render(scene, camera)
  if (reduce && intro >= 1) { running = false; return }
  if (visible && !document.hidden) requestAnimationFrame(frame); else running = false
}
const start = () => { if (!running && visible && !document.hidden) { running = true; last = performance.now(); requestAnimationFrame(frame) } }
new IntersectionObserver(es => { visible = es[0].isIntersecting; start() }).observe(box)
document.addEventListener('visibilitychange', start)
start()
requestAnimationFrame(() => box.classList.add('ready'))
