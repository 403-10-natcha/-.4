import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="เกมสูตรฟิสิกส์พลิกปฐพี",
    page_icon="😿",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff1f7, #e8f4ff);
}
h1 {
    color: #9b4d91;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("🐾 เกมสูตรฟิสิกส์พลิกปฐพี")
st.markdown(
    "<p style='text-align:center;color:#765477'>"
    "การเคลื่อนที่แนวตรง ระดับชั้น ม.4"
    "</p>",
    unsafe_allow_html=True
)

game = r"""
<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #fff7fc;
    color: #49364d;
}
.container {
    max-width: 850px;
    margin: auto;
    padding: 18px;
}
.card {
    background: white;
    border-radius: 22px;
    padding: 22px;
    margin: 15px 0;
    box-shadow: 0 5px 18px #d9bfd8;
}
.cat {
    text-align: center;
    font-size: 95px;
    animation: bounce 2s infinite;
}
@keyframes bounce {
    0%,100% { transform: translateY(0); }
    50% { transform: translateY(-9px); }
}
h2 { color: #a64d91; }
button {
    border: none;
    border-radius: 13px;
    padding: 13px 18px;
    margin: 6px 3px;
    background: #c77dba;
    color: white;
    font-size: 16px;
    cursor: pointer;
}
button:hover { background: #a64d91; }
.answer {
    display: block;
    width: 100%;
    text-align: left;
    background: #eee7ff;
    color: #49364d;
}
.answer:hover { background: #d9caff; }
.info {
    display: flex;
    justify-content: space-around;
    flex-wrap: wrap;
    gap: 10px;
    font-weight: bold;
}
.info div {
    background: #fff0f7;
    padding: 12px;
    border-radius: 12px;
}
#message {
    font-weight: bold;
    min-height: 25px;
    color: #a64d91;
}
.small { color: #88758b; font-size: 13px; }
</style>
</head>

<body>
<div class="container">

<div class="card">
    <h2 style="text-align:center">
        🐾 ยินดีต้อนรับสู่โลกของมะลิ
    </h2>
    <div class="cat" id="cat">😿</div>
    <div>วิธีเล่น: <span id="howtoplay">ตอบคำถามเพื่อหาเงินมาซื้อของกินให้มะลิ 
    ตอบคำถามถูก 1 ข้อ จะได้รับเหรียญ 10 เหรียญ และคะแนน 10 คะแนน 
    ตอบคำถามผิด 1 ข้อ ความสุขของแมวจะลดลง 10 หน่วย และคะแนนไม่เพิ่มไม่ลด</span></div>
    <h2 style="text-align:center" id="catName">มะลิหิวมาก</h2>
    <p style="text-align:center" id="catMood">มะลิกำลังรอเล่นกับคุณ!</p>

    <div class="info">
        <div>🪙 เหรียญ: <span id="coins">0</span></div>
        <div>❤️ ความสุข: <span id="happiness">0</span>/100</div>
        <div>⭐ คะแนน: <span id="score">0</span></div>
    </div>
</div>

<div class="card">
    <h2>📚 ภารกิจตอบคำถามฟิสิกส์</h2>
    <p id="progress">ข้อที่ 1 / 10</p>
    <h3 id="question">คำถาม</h3>
    <div id="answers"></div>
    <p id="message"></p>
    <button onclick="nextQuestion()" id="nextBtn" style="display:none">
        ข้อต่อไป ➜
    </button>
    <button onclick="restartQuiz()">เริ่มทำแบบทดสอบใหม่</button>
    <button onclick="answer()">จ่าย 10 เหรียญ เพื่อเฉลย</button>
</div>

<div class="card">
    <h2>🍖 ร้านอาหารของมะลิ</h2>
    <p>นำเหรียญที่ได้จากการตอบคำถามมาแลกอาหารให้แมว</p>
    <button onclick="feed(5)">🥛 ซื้อนมให้มะลิ (5 เหรียญ)</button>
    <button onclick="feed(10)">🐟 ซื้อปลาให้มะลิ (10 เหรียญ)</button>
    <button onclick="feed(20)">🍗 ซื้อไก่ให้มะลิ (20 เหรียญ)</button>
    <p id="feedMessage"></p>
</div>

<div class="card">
    <h2>📖 สูตรฟิสิกส์ที่ควรรู้</h2>
    <p><b>1. อัตราเร็วเฉลี่ย</b> = ระยะทาง / เวลา</p>
    <p><b>2. ความเร็วเฉลี่ย</b> = การกระจัด / เวลา</p>
    <p><b>3. ความเร่ง</b> = (ความเร็วปลาย - ความเร็วต้น) / เวลา</p>
    <p><b>4. สมการความเร็ว</b> v = u + at</p>
    <p><b>5. สมการการกระจัด</b> s = ut + ½at²</p>
    <p><b>6. สมการความเร็วและการกระจัด</b> v² = u² + 2as</p>
</div>

<div class="card">
    <h2>💾 ข้อมูลเกม</h2>
    <p class="small">ข้อมูลจะถูกบันทึกไว้ในเบราว์เซอร์เครื่องนี้</p>
    <button onclick="resetGame()">รีเซ็ตข้อมูลเกม</button>
</div>

</div>

<script>
const questions = [
{
q:"1. วัตถุเคลื่อนที่ได้ระยะทาง 100 เมตร ในเวลา 20 วินาที อัตราเร็วเฉลี่ยเท่าใด?",
a:["2 m/s","5 m/s","10 m/s","20 m/s"],
c:1,
e:"อัตราเร็วเฉลี่ย = ระยะทาง / เวลา = 100 / 20 = 5 m/s"
},
{
q:"2. หน่วย SI ของความเร่งคือข้อใด?",
a:["m/s","m/s²","km/h","m²/s"],
c:1,
e:"ความเร่งมีหน่วยเป็นเมตรต่อวินาทีกำลังสอง (m/s²)"
},
{
q:"3. วัตถุมีความเร็วต้น 0 m/s และมีความเร่ง 2 m/s² เป็นเวลา 5 วินาที ความเร็วปลายเท่าใด?",
a:["5 m/s","7 m/s","10 m/s","15 m/s"],
c:2,
e:"v = u + at = 0 + (2 × 5) = 10 m/s"
},
{
q:"4. ข้อใดหมายถึงการกระจัด?",
a:["ความยาวของเส้นทางทั้งหมด","ระยะตรงจากจุดเริ่มต้นถึงจุดสุดท้ายพร้อมทิศทาง","เวลาที่ใช้เคลื่อนที่","อัตราการเปลี่ยนระยะทาง"],
c:1,
e:"การกระจัดคือการเปลี่ยนตำแหน่งจากจุดเริ่มต้นไปจุดสุดท้ายพร้อมทิศทาง"
},
{
q:"5. วัตถุเคลื่อนที่ด้วยความเร็วคงที่ 10 m/s เป็นเวลา 4 วินาที จะได้การกระจัดเท่าใด?",
a:["10 m","20 m","40 m","50 m"],
c:2,
e:"s = vt = 10 × 4 = 40 เมตร"
},
{
q:"6. ถ้าวัตถุมีความเร็วต้น 5 m/s ความเร่ง 3 m/s² และเวลา 2 วินาที ความเร็วปลายเท่าใด?",
a:["8 m/s","10 m/s","11 m/s","15 m/s"],
c:2,
e:"v = u + at = 5 + (3 × 2) = 11 m/s"
},
{
q:"7. วัตถุหยุดนิ่ง หมายถึงข้อใด?",
a:["ความเร็วเป็นศูนย์","ความเร่งเป็นศูนย์เสมอ","ระยะทางเป็นศูนย์เสมอ","ไม่มีแรงกระทำเสมอ"],
c:0,
e:"หยุดนิ่งหมายถึงความเร็ว ณ ขณะนั้นเป็นศูนย์"
},
{
q:"8. กราฟตำแหน่ง-เวลา มีความชันแสดงถึงอะไร?",
a:["มวล","แรง","ความเร็ว","พลังงาน"],
c:2,
e:"ความชันของกราฟตำแหน่ง-เวลาแสดงถึงความเร็ว"
},
{
q:"9. วัตถุมีความเร็วต้น 20 m/s และความเร็วปลาย 10 m/s ในเวลา 5 วินาที ความเร่งเฉลี่ยเท่าใด?",
a:["-2 m/s²","2 m/s²","5 m/s²","10 m/s²"],
c:0,
e:"a = (v-u)/t = (10-20)/5 = -2 m/s²"
},
{
q:"10. สมการใดใช้หาการกระจัดเมื่อทราบความเร็วต้น ความเร่ง และเวลา?",
a:["v = u + at","s = ut + ½at²","F = ma","P = W/t"],
c:1,
e:"สมการการกระจัดคือ s = ut + ½at²"
}
];

let coins = Number(localStorage.getItem("physicsCoins") || 0);
let score = Number(localStorage.getItem("physicsScore") || 0);
let happiness = Number(localStorage.getItem("physicsHappy") || 0);
let current = 0;
let answered = false;

function save() {
    localStorage.setItem("physicsCoins", coins);
    localStorage.setItem("physicsScore", score);
    localStorage.setItem("physicsHappy", happiness);
}

function update() {
    document.getElementById("coins").textContent = coins;
    document.getElementById("score").textContent = score;
    document.getElementById("happiness").textContent = happiness;
    save();
}

function showQuestion() {
    answered = false;
    document.getElementById("progress").textContent =
        "ข้อที่ " + (current+1) + " / " + questions.length;

    document.getElementById("question").textContent = questions[current].q;
    document.getElementById("message").textContent = "";
    document.getElementById("nextBtn").style.display = "none";

    const area = document.getElementById("answers");
    area.innerHTML = "";

    questions[current].a.forEach((choice, i) => {
        const btn = document.createElement("button");
        btn.className = "answer";
        btn.textContent = choice;
        btn.onclick = () => checkAnswer(i);
        area.appendChild(btn);
    });
}

function checkAnswer(i) {
    if (answered) return;
    answered = true;

    const q = questions[current];
    const buttons = document.querySelectorAll(".answer");

    if (i === q.c) {
        score += 10;
        coins += 10;
        document.getElementById("message").textContent =
            "🎉 ถูกต้อง! +10 คะแนน +10 เหรียญ";
    } else {
        happiness -= 10;
        document.getElementById("message").textContent =
            "❌ ยังไม่ถูกนะ คำตอบที่ถูกคือ " +
            q.a[q.c] + " — " + q.e;
    }

    buttons.forEach((btn, index) => {
        btn.disabled = true;
        if (index === q.c) {
            btn.style.background = "#b9edc7";
        } else if (index === i) {
            btn.style.background = "#ffc5c5";
        }
    });

    if (i === q.c) {
        document.getElementById("message").textContent += " | " + q.e;
    }

    update();
    document.getElementById("nextBtn").style.display = "inline-block";
}

function nextQuestion() {
    if (!answered) return;

    current++;
    if (current >= questions.length) {
        document.getElementById("question").textContent =
            "🏆 ทำแบบทดสอบครบแล้ว!";
        document.getElementById("answers").innerHTML =
            "<h3>คุณได้รับคะแนนรวม " + score + " คะแนน</h3>";
        document.getElementById("message").textContent =
            "เก่งมาก! อย่าลืมนำเหรียญไปเลี้ยงมะลินะ 🐱";
        document.getElementById("progress").textContent = "จบภารกิจ";
        document.getElementById("nextBtn").style.display = "none";
        return;
    }
    showQuestion();
}

function restartQuiz() {
    current = 0;
    showQuestion();
}

function feed(price) {
    const msg = document.getElementById("feedMessage");

    if (coins < price) {
        msg.textContent = "เหรียญไม่พอ! ลองทำแบบทดสอบก่อนนะ 🥺";
        return;
    }

    if (happiness >= 100) {
        msg.textContent = "มะลิมีความสุขเต็มแล้ว!";
        return;
    }

    coins -= price;
    happiness = Math.min(100, happiness + price * 1);

    document.getElementById("cat").textContent = "😻";
    document.getElementById("catMood").textContent =
        "มะลิมีความสุขมาก ขอบคุณที่ให้อาหารนะ!";
    msg.textContent = "มะลิกินอาหารอย่างมีความสุข! ❤️";

    update();
}


function resetGame() {

    // หยุดตัวจับเวลาและเวลาการแสดงหน้าแมว
    clearInterval(timerInterval);
    clearTimeout(catTimeout);

    // รีเซ็ตข้อมูลทั้งหมด
    coins = 0;
    score = 0;
    happiness = 0;

    current = 0;
    answered = false;
    quizStarted = false;
    quizEnded = false;
    lastWasCorrect = false;
    timer = 60;

    // ล้างข้อมูลที่บันทึกไว้
    localStorage.removeItem("physicsCoins");
    localStorage.removeItem("physicsScore");
    localStorage.removeItem("physicsHappy");

    // อัปเดตข้อมูลใหม่
    update();
    updateTimer();

    // ซ่อนแบบทดสอบ
    document.getElementById("quizArea").style.display = "none";

    // คืนค่าปุ่มเริ่มเกม
    const startBtn = document.getElementById("startBtn");
    startBtn.disabled = false;
    startBtn.textContent = "▶ เริ่มทำแบบทดสอบ";

    // รีเซ็ตหน้าคำถาม
    document.getElementById("question").textContent = "";
    document.getElementById("answers").innerHTML = "";
    document.getElementById("progress").textContent = "ข้อที่ 1 / 10";
    document.getElementById("message").textContent = "";

    // รีเซ็ตปุ่มเฉลยและปุ่มถัดไป
    document.getElementById("nextBtn").style.display = "none";

    const revealBtn = document.getElementById("revealBtn");
    revealBtn.style.display = "none";
    revealBtn.disabled = false;
    revealBtn.textContent = "💡 ดูเฉลย (10 เหรียญ)";

    // รีเซ็ตแมว
    document.getElementById("cat").textContent = "😿";

    document.getElementById("catName").textContent =
        "มะลิหิวมาก";

    document.getElementById("catMood").textContent =
        "มะลิกำลังรอเล่นกับคุณ!";

    // รีเซ็ตข้อความร้านอาหาร
    document.getElementById("feedMessage").textContent =
        "เริ่มต้นใหม่แล้ว! มะลิกำลังรอคุณอยู่ 🐱";

    // รีเซ็ตข้อความเวลาและข้อมูล
    update();
    updateTimer();
}
