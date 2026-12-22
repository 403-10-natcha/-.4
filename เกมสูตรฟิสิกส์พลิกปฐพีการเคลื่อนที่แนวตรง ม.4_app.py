<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>เกมสูตรฟิสิกส์พลิกปฐพี • การเคลื่อนที่แนวตรง ม.4</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<style>
:root {
  --ink:#3d4564;
  --muted:#78809a;
  --pink:#ff8fab;
  --purple:#9b8cff;
  --mint:#8fe3cf;
  --glass:rgba(255,255,255,.78);
}

* { box-sizing:border-box; }

body {
  margin:0;
  font-family:'Kanit',sans-serif;
  color:var(--ink);
  background:linear-gradient(135deg,#fce4ec,#e4e9ff 48%,#dff8f0);
  min-height:100vh;
  overflow:hidden;
}

#scene {
  position:fixed;
  inset:0;
  width:100%;
  height:100%;
  display:block;
}

.panel {
  position:fixed;
  background:var(--glass);
  backdrop-filter:blur(16px);
  border:1px solid rgba(255,255,255,.8);
  box-shadow:0 12px 40px #6e6a9b20;
  border-radius:22px;
  z-index:2;
}

.top {
  top:16px;
  left:50%;
  transform:translateX(-50%);
  padding:10px 20px;
  display:flex;
  gap:18px;
  align-items:center;
  white-space:nowrap;
}

.brand { font-weight:600;font-size:18px; }

.coin {
  background:#fff4cc;
  padding:7px 14px;
  border-radius:15px;
  font-weight:600;
  color:#9a6a00;
}

.left { left:16px;top:90px;width:250px;padding:17px; }
.right { right:16px;top:90px;width:280px;padding:17px; }

h2 { font-size:18px;margin:0 0 8px;font-weight:600; }
p { margin:5px 0; }
.sub { font-size:12px;color:var(--muted); }

.pet-status {
  background:#fff;
  border-radius:15px;
  padding:12px;
  margin:12px 0;
}

.statusline {
  display:flex;
  justify-content:space-between;
  font-size:13px;
}

.progress {
  height:9px;
  background:#eeeaf8;
  border-radius:10px;
  overflow:hidden;
  margin-top:7px;
}

.bar {
  height:100%;
  background:linear-gradient(90deg,#ff9bb5,#a99aff);
  width:0%;
  transition:width .3s;
}

.foodbtn,.mainbtn {
  border:0;
  border-radius:14px;
  padding:10px 14px;
  font-family:inherit;
  font-size:14px;
  font-weight:500;
  cursor:pointer;
  transition:.2s;
}

.foodbtn {
  background:linear-gradient(135deg,#ff9eb5,#ffbfd0);
  color:#753d58;
  width:100%;
  margin-top:7px;
}

.mainbtn {
  background:linear-gradient(135deg,#9284ff,#b5aaff);
  color:white;
}

.foodbtn:hover,.mainbtn:hover {
  transform:translateY(-2px);
  filter:brightness(1.03);
}

.quiz {
  bottom:16px;
  left:50%;
  transform:translateX(-50%);
  width:min(570px,calc(100% - 32px));
  padding:17px 20px;
}

.quizhead {
  display:flex;
  justify-content:space-between;
  align-items:center;
}

.qtext {
  font-size:17px;
  font-weight:500;
  margin:10px 0;
}

.answers {
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:8px;
}

.answer {
  background:#fff;
  border:1px solid #e7e5f2;
  border-radius:12px;
  padding:9px;
  text-align:left;
  font-family:inherit;
  color:var(--ink);
  cursor:pointer;
  font-size:13px;
}

.answer:hover {
  border-color:#9b8cff;
  background:#f8f6ff;
}

.answer:disabled {
  cursor:default;
  opacity:.75;
}

.feedback {
  min-height:24px;
  font-size:13px;
  font-weight:500;
  margin-top:8px;
}

.next { float:right; }

.floating {
  position:fixed;
  z-index:10;
  pointer-events:none;
  font-weight:700;
  font-size:22px;
  animation:floatup 1.35s ease-out forwards;
  text-shadow:0 2px 8px #fff;
}

@keyframes floatup {
  0% { opacity:0;transform:translateY(10px) scale(.8); }
  15% { opacity:1; }
  100% { opacity:0;transform:translateY(-75px) scale(1.1); }
}

.hint {
  position:fixed;
  bottom:10px;
  right:14px;
  font-size:11px;
  color:#6c7290;
  z-index:1;
}

@media(max-width:760px) {
  body {
    overflow:auto;
    min-height:100vh;
    padding-bottom:360px;
  }

  .top {
    top:8px;
    width:calc(100% - 16px);
    justify-content:center;
    gap:8px;
    padding:8px;
  }

  .brand { font-size:13px; }
  .coin { font-size:12px;padding:6px 9px; }

  .left {
    top:65px;
    left:8px;
    width:calc(50% - 12px);
    padding:11px;
  }

  .right {
    top:65px;
    right:8px;
    width:calc(50% - 12px);
    padding:11px;
  }

  .quiz {
    bottom:8px;
    padding:12px;
  }

  .qtext { font-size:14px; }
  .answer { font-size:12px;padding:7px; }
  .hint { display:none; }
  h2 { font-size:15px; }
}
</style>
</head>

<body>

<canvas id="scene"></canvas>

<div class="panel top">
  <div class="brand">🐾 สูตรฟิสิกส์พลิกปฐพี</div>
  <div class="coin">🪙 <span id="coins">0</span> เหรียญ</div>
</div>

<section class="panel left">
  <h2>🐱 บ้านของมะลิ</h2>
  <p class="sub">คลิกค้างแล้วลากเพื่อหมุนกล้อง • ล้อเมาส์เพื่อซูม</p>

  <div class="pet-status">
    <div class="statusline">
      <b id="mood">มะลิกำลังหิว</b>
      <span id="fed">0/10 มื้อ</span>
    </div>

    <div class="progress">
      <div class="bar" id="hungerbar"></div>
    </div>

    <p class="sub" id="petmsg">ช่วยหาเหรียญแล้วซื้ออาหารให้มะลิกันนะ</p>
  </div>

  <button class="foodbtn" id="feedBtn">
    🍣 ให้อาหารมะลิ • 150 เหรียญ
  </button>

  <p class="sub" id="feedInfo">ให้อาหารได้สูงสุด 10 ครั้งใน 24 ชั่วโมง</p>
</section>

<section class="panel right">
  <h2>📘 คู่มือภารกิจ</h2>
  <p>ตอบคำถามการเคลื่อนที่แนวตรงให้ถูกเพื่อรับเหรียญ</p>
  <p>✨ ตอบถูก <b>+100 เหรียญ</b></p>
  <p>💡 ตอบผิดไม่ได้รับเหรียญ</p>
  <p>🍱 อาหารหนึ่งมื้อราคา <b>150 เหรียญ</b></p>
  <p class="sub">ทำแบบทดสอบครบ 10 ข้อแล้วลองเลี้ยงมะลิให้อิ่ม!</p>

  <button class="mainbtn" id="restartBtn">เริ่มแบบทดสอบใหม่</button>
</section>

<section class="panel quiz">
  <div class="quizhead">
    <b id="qcount">ข้อ 1 / 10</b>
    <span class="sub">ระดับ: ง่าย → ยาก</span>
  </div>

  <div class="qtext" id="question">กำลังโหลดคำถาม...</div>
  <div class="answers" id="answers"></div>
  <div class="feedback" id="feedback"></div>

  <button class="mainbtn next" id="nextBtn" style="display:none">
    ข้อต่อไป →
  </button>
</section>

<div class="hint">โลก 3D Low-Poly • Three.js + OrbitControls</div>

<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
  }
}
</script>

<script type="module">

import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const canvas = document.querySelector('#scene');

const renderer = new THREE.WebGLRenderer({
  canvas,
  antialias:true,
  alpha:true
});

renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.setSize(innerWidth,innerHeight);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
scene.background = new THREE.Color('#e9eaff');
scene.fog = new THREE.Fog('#e9eaff',13,28);

const camera = new THREE.PerspectiveCamera(
  42,innerWidth/innerHeight,.1,100
);

camera.position.set(5,5.3,8);

const controls = new OrbitControls(camera,renderer.domElement);
controls.target.set(0,1.25,0);
controls.enableDamping = true;
controls.minDistance = 4;
controls.maxDistance = 13;
controls.maxPolarAngle = Math.PI/2.05;
controls.minPolarAngle = .25;

scene.add(new THREE.HemisphereLight(0xffffff,0xb5a9cf,2));

const sun = new THREE.DirectionalLight(0xffffff,2.2);
sun.position.set(-4,8,5);
sun.castShadow = true;
sun.shadow.mapSize.set(1024,1024);
scene.add(sun);

const mat = (color,roughness=1) =>
  new THREE.MeshStandardMaterial({color,roughness});

const floorMat = mat('#d7e9e8');
const wallMat = mat('#f8dce8');
const trimMat = mat('#b9b2ee');

function box(w,h,d,m,x,y,z) {
  const o = new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);
  o.position.set(x,y,z);
  o.castShadow = true;
  o.receiveShadow = true;
  scene.add(o);
  return o;
}

box(12,.25,12,floorMat,0,-.15,0);
box(12,6,.2,wallMat,0,2.8,-5.8);
box(.2,6,12,mat('#e5dcff'),-5.8,2.8,0);
box(12,.12,.25,trimMat,0,.02,-5.65);

for(let i=0;i<5;i++) {
  const orb = new THREE.Mesh(
    new THREE.SphereGeometry(.22,8,6),
    mat(['#ffb7c9','#b9b0ff','#a4e8d8'][i%3])
  );

  orb.position.set(-4.7+i*2.3,4.9,-5.55);
  scene.add(orb);
}

const rug = new THREE.Mesh(
  new THREE.CylinderGeometry(2.5,2.5,.08,12),
  mat('#f5c6d7')
);

rug.position.set(0,-.01,0);
rug.receiveShadow = true;
scene.add(rug);

box(.8,1.2,.7,mat('#b6d8ff'),-4,.55,-3.9);
box(.85,.12,.75,mat('#fff0b8'),-4,1.2,-3.9);

const cat = new THREE.Group();
scene.add(cat);

function sphere(parent,r,scale,m,pos) {
  const o = new THREE.Mesh(
    new THREE.SphereGeometry(r,10,8),m
  );

  o.scale.set(...scale);
  o.position.set(...pos);
  o.castShadow = true;
  parent.add(o);
  return o;
}

const fur = mat('#f3a66f');
const cream = mat('#ffe0bd');
const pink = mat('#ef91a9');
const dark = mat('#51465d');
const eye = mat('#38435a');

sphere(cat,.7,[1,.85,.85],fur,[0,1.05,0]);
sphere(cat,.53,[.82,.9,.8],fur,[0,1.85,.05]);
sphere(cat,.25,[1,1,1],cream,[0,1.55,.52]);

for(const s of [-1,1]) {

  const ear = new THREE.Mesh(
    new THREE.ConeGeometry(.24,.55,5),fur
  );

  ear.position.set(s*.34,2.3,.02);
  ear.rotation.z = s*-.22;
  ear.castShadow = true;
  cat.add(ear);

  const inner = new THREE.Mesh(
    new THREE.ConeGeometry(.12,.32,5),pink
  );

  inner.position.set(s*.34,2.32,.13);
  inner.rotation.z = s*-.22;
  cat.add(inner);

  sphere(cat,.075,[.65,1,1],eye,[s*.2,1.94,.48]);
  sphere(cat,.035,[1,1,1],mat('#ffffff'),[s*.2-.02,1.97,.53]);
  sphere(cat,.11,[.8,.7,.6],cream,[s*.43,1.72,.38]);

  const leg = new THREE.Mesh(
    new THREE.CylinderGeometry(.13,.16,.55,6),fur
  );

  leg.position.set(s*.42,.48,.05);
  leg.castShadow = true;
  cat.add(leg);
}

const nose = new THREE.Mesh(
  new THREE.ConeGeometry(.09,.12,3),pink
);

nose.rotation.x = Math.PI/2;
nose.position.set(0,1.76,.62);
cat.add(nose);

const tail = new THREE.Mesh(
  new THREE.CylinderGeometry(.09,.14,1.05,6),fur
);

tail.position.set(.68,1.15,-.48);
tail.rotation.z = -.8;
cat.add(tail);

const mouthMat = new THREE.MeshStandardMaterial({color:'#8a5364'});
const mouth = new THREE.Group();
cat.add(mouth);

const m1 = new THREE.Mesh(
  new THREE.TorusGeometry(.10,.018,5,12,Math.PI),
  mouthMat
);

m1.position.set(-.07,1.65,.59);
m1.rotation.z = Math.PI;
mouth.add(m1);

const m2 = m1.clone();
m2.position.x = .07;
mouth.add(m2);

const bowl = new THREE.Mesh(
  new THREE.CylinderGeometry(.48,.38,.22,10),
  mat('#8f8bda')
);

bowl.position.set(1.6,.05,1);
bowl.castShadow = true;
scene.add(bowl);

const foodGroup = new THREE.Group();
scene.add(foodGroup);

for(let i=0;i<4;i++) {
  const piece = new THREE.Mesh(
    new THREE.SphereGeometry(.13,7,6),
    mat('#ff9f80')
  );

  piece.position.set(
    1.35+(i%2)*.42,
    .2,
    .83+Math.floor(i/2)*.35
  );

  piece.scale.set(1,.65,1);
  foodGroup.add(piece);
}

foodGroup.visible = false;

let happyUntil = 0;

function setHappy() {
  happyUntil = performance.now()+2600;
  mouth.scale.set(1,1.8,1);
  cat.rotation.z = .04;
}

function animate() {
  requestAnimationFrame(animate);
  controls.update();

  cat.position.y = Math.sin(performance.now()*.0018)*.035;
  cat.rotation.y = Math.sin(performance.now()*.0007)*.08;

  if(performance.now()>happyUntil) {
    mouth.scale.set(1,1,1);
    cat.rotation.z = 0;
  }

  renderer.render(scene,camera);
}

animate();

addEventListener('resize',()=>{
  camera.aspect = innerWidth/innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth,innerHeight);
});

// ===============================
// ระบบคำถามฟิสิกส์
// ===============================

const questions = [
{
q:'นักเรียนเดินไปทางตะวันออก 6 m แล้วย้อนกลับไปทางตะวันตก 2 m ระยะทางและการกระจัดตามลำดับคือเท่าใด?',
a:['6 m และ 2 m ตะวันออก','8 m และ 4 m ตะวันออก','8 m และ 4 m ตะวันตก','4 m และ 8 m ตะวันออก'],
c:1,
e:'ระยะทาง = 6 + 2 = 8 m และการกระจัด = 6 - 2 = 4 m ไปทางตะวันออก'
},
{
q:'รถยนต์มีอัตราเร็ว 72 km/h เท่ากับกี่ m/s?',
a:['10 m/s','15 m/s','20 m/s','25 m/s'],
c:2,
e:'72 × 5/18 = 20 m/s'
},
{
q:'นักวิ่งวิ่งครบ 1 รอบสนามยาว 400 m ใน 50 s อัตราเร็วเฉลี่ยและความเร็วเฉลี่ยตามลำดับคือเท่าใด?',
a:['8 m/s และ 0 m/s','0 m/s และ 8 m/s','8 m/s และ 8 m/s','4 m/s และ 0 m/s'],
c:0,
e:'อัตราเร็วเฉลี่ย = 8 m/s ส่วนความเร็วเฉลี่ย = 0 m/s'
},
{
q:'รถเริ่มจากหยุดนิ่ง มีความเร่งคงที่ 2 m/s² นาน 5 s ความเร็วปลายเป็นเท่าใด?',
a:['5 m/s','8 m/s','10 m/s','12 m/s'],
c:2,
e:'v = u + at = 0 + (2)(5) = 10 m/s'
},
{
q:'รถจักรยานยนต์เคลื่อนที่ 20 m/s แล้วเบรกจนหยุดใน 4 s ระยะทางขณะเบรกเท่าใด?',
a:['20 m','30 m','40 m','80 m'],
c:2,
e:'s = ((20+0)/2)(4) = 40 m'
},
{
q:'กราฟ v-t เป็นเส้นตรงจาก (0 s, 0 m/s) ถึง (6 s, 12 m/s) ระยะทางใน 6 s เท่าใด?',
a:['18 m','24 m','36 m','72 m'],
c:2,
e:'พื้นที่ใต้กราฟ = ½ × 6 × 12 = 36 m'
},
{
q:'ปล่อยก้อนหินตกอิสระจากตึกสูง 80 m เมื่อ g = 10 m/s² จะใช้เวลากี่วินาทีถึงพื้น?',
a:['2 s','3 s','4 s','8 s'],
c:2,
e:'80 = 5t² ดังนั้น t = 4 s'
},
{
q:'โยนลูกบอลขึ้นในแนวดิ่งด้วยความเร็วต้น 30 m/s เมื่อ g = 10 m/s² ความสูงสูงสุดจากจุดโยนเท่าใด?',
a:['30 m','40 m','45 m','60 m'],
c:2,
e:'0 = 900 - 20s ดังนั้น s = 45 m'
},
{
q:'รถ A เริ่มจากหยุดนิ่งด้วยความเร่ง 4 m/s² ส่วนรถ B เคลื่อนที่ด้วยความเร็วคงที่ 12 m/s จากตำแหน่งเดียวกันและทิศเดียวกัน จะพบกันอีกครั้งเมื่อใด?',
a:['3 s','4 s','6 s','12 s'],
c:2,
e:'2t² = 12t ดังนั้น t = 6 s'
},
{
q:'บอลลูนลอยขึ้นด้วยความเร็วคงที่ 10 m/s ที่ความสูง 40 m แล้วปล่อยก้อนหินลงมา เมื่อ g = 10 m/s² ก้อนหินจะถึงพื้นในเวลากี่วินาที?',
a:['2 s','3 s','4 s','5 s'],
c:2,
e:'-40 = 10t - 5t² ดังนั้น t = 4 s'
}
];

// ===============================
// ระบบเหรียญและแบบทดสอบ
// ===============================

const $ = id => document.getElementById(id);

function storageGet(key,fallback) {
  try {
    return localStorage.getItem(key) ?? fallback;
  } catch {
    return fallback;
  }
}

function storageSet(key,value) {
  try {
    localStorage.setItem(key,value);
  } catch {}
}

let coins = Math.max(0,Number(storageGet('physicsCoins','0'))||0);
let index = 0;
let answered = false;
let correctCount = 0;
let feedLog = [];

try {
  const parsed = JSON.parse(storageGet('physicsFeedLog','[]'));
  feedLog = Array.isArray(parsed)
    ? parsed.filter(t=>Number.isFinite(t))
    : [];
} catch {
  feedLog = [];
}

function save() {
  storageSet('physicsCoins',String(coins));
  storageSet('physicsFeedLog',JSON.stringify(feedLog));
}

function updateCoins() {
  $('coins').textContent = coins;
}

function floatText(txt,color='#ff9b45',x=innerWidth/2,y=innerHeight/2) {
  const el = document.createElement('div');
  el.className = 'floating';
  el.textContent = txt;
  el.style.color = color;
  el.style.left = x+'px';
  el.style.top = y+'px';

  document.body.appendChild(el);
  setTimeout(()=>el.remove(),1400);
}

function renderQuestion() {
  answered = false;

  $('qcount').textContent = `ข้อ ${index+1} / 10`;
  $('question').textContent = questions[index].q;
  $('answers').innerHTML = '';
  $('feedback').textContent = '';
  $('nextBtn').style.display = 'none';

  questions[index].a.forEach((a,i)=>{
    const b = document.createElement('button');
    b.className = 'answer';
    b.textContent = `${'กขคง'[i]}. ${a}`;
    b.onclick = ()=>choose(i,b);
    $('answers').appendChild(b);
  });
}

function choose(i,btn) {
  if(answered) return;

  answered = true;

  const q = questions[index];

  [...$('answers').children].forEach(b=>{
    b.disabled = true;
  });

  if(i===q.c) {
    coins += 100;
    correctCount++;

    save();
    updateCoins();

    $('feedback').style.color = '#249b78';
    $('feedback').textContent = '✓ ถูกต้อง! +100 เหรียญ — '+q.e;

    floatText('+100 🪙','#d18b00',innerWidth/2,innerHeight*.58);

  } else {
    $('feedback').style.color = '#d56c85';
    $('feedback').textContent = 'ยังไม่ถูกนะ ลองจำสูตรไว้: '+q.e;

    floatText('ลองอีกครั้งนะ','#d56c85',innerWidth/2,innerHeight*.58);
  }

  btn.style.borderColor = i===q.c ? '#61c9a8' : '#ff9eb5';

  $('nextBtn').style.display = 'inline-block';
  $('nextBtn').textContent = index===9 ? 'ดูผลลัพธ์' : 'ข้อต่อไป →';
}

$('nextBtn').onclick = ()=>{
  if(index<9) {
    index++;
    renderQuestion();
  } else {
    $('question').textContent = `ทำครบแล้ว! ตอบถูก ${correctCount}/10 ข้อ`;
    $('answers').innerHTML = '';
    $('feedback').textContent = 'เก่งมาก! เริ่มใหม่เพื่อสะสมเหรียญเพิ่มได้';
    $('nextBtn').style.display = 'none';
    $('qcount').textContent = 'จบภารกิจ';
  }
};

$('restartBtn').onclick = ()=>{
  index = 0;
  correctCount = 0;
  renderQuestion();
};

// ===============================
// ระบบให้อาหารแมว
// ===============================

const DAY = 86400000;

function cleanLog() {
  feedLog = feedLog.filter(t=>Date.now()-t<DAY);
  storageSet('physicsFeedLog',JSON.stringify(feedLog));
}

function updatePet() {
  cleanLog();

  const n = feedLog.length;

  $('fed').textContent = `${n}/10 มื้อ`;
  $('hungerbar').style.width = (n*10)+'%';

  $('mood').textContent =
    n>=10 ? 'มะลิอิ่มแล้ว 💖' :
    n===0 ? 'มะลิกำลังหิว' :
    'มะลิกำลังอิ่มขึ้น';

  $('petmsg').textContent =
    n>=10 ? 'มะลิอิ่มแล้ว พรุ่งนี้ค่อยมาใหม่นะ' :
    n>0 ? 'ขอบคุณสำหรับอาหารนะ เมี้ยว!' :
    'ช่วยหาเหรียญแล้วซื้ออาหารให้มะลิกันนะ';

  $('feedBtn').disabled = n>=10;

  $('feedBtn').textContent =
    n>=10 ? '💗 มะลิอิ่มแล้ว' :
    '🍣 ให้อาหารมะลิ • 150 เหรียญ';

  if(n>=10) {
    const remaining = DAY-(Date.now()-Math.min(...feedLog));

    $('feedInfo').textContent =
      'กลับมาให้อาหารได้อีกครั้งใน '+
      Math.ceil(remaining/3600000)+' ชั่วโมงโดยประมาณ';

  } else {
    $('feedInfo').textContent =
      'ให้อาหารได้สูงสุด 10 ครั้งใน 24 ชั่วโมง';
  }
}

$('feedBtn').onclick = ()=>{
  cleanLog();

  if(feedLog.length>=10) {
    floatText('มะลิอิ่มแล้ว 💗','#a17be8');
    return;
  }

  if(coins<150) {
    floatText('เหรียญไม่พอ! ต้องมี 150 🪙','#d65d78');
    $('feedInfo').textContent =
      'เหรียญไม่พอ! ตอบคำถามเพื่อรับเหรียญเพิ่ม';
    return;
  }

  coins -= 150;
  feedLog.push(Date.now());

  save();
  updateCoins();
  updatePet();
  setHappy();

  foodGroup.visible = true;

  floatText('-150 🪙','#d65d78',innerWidth*.18,innerHeight*.45);
  floatText('ง่ำๆ ขอบคุณนะ! 😻','#249b78',innerWidth*.5,innerHeight*.42);

  setTimeout(()=>{
    foodGroup.visible = false;
  },1800);
};

updateCoins();
renderQuestion();
updatePet();

setInterval(updatePet,60000);

</script>
</body>
</html>
