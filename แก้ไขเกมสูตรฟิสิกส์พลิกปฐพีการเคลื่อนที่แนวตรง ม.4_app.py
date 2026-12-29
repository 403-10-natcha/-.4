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
    max-width: 1050px;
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

h2 { color: #a64d91; }

button {
    border: none;
    border-radius: 13px;
    padding: 12px 16px;
    margin: 6px 3px;
    background: #c77dba;
    color: white;
    font-size: 15px;
    cursor: pointer;
}

button:hover { background: #a64d91; }

button:disabled {
    background: #ccc;
    cursor: not-allowed;
}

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

.cat {
    text-align: center;
    font-size: 90px;
    min-height: 115px;
    animation: bounce 2s infinite;
}

@keyframes bounce {
    0%,100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}

.small {
    color: #88758b;
    font-size: 13px;
}

#message {
    font-weight: bold;
    min-height: 25px;
    color: #a64d91;
}

#timer {
    font-size: 25px;
    font-weight: bold;
    color: #d45b80;
    text-align: center;
}

.game-layout {
    display: grid;
    grid-template-columns: 0.85fr 1.5fr;
    gap: 15px;
    align-items: start;
}

.left-panel {
    background: #fff0f7;
    border-radius: 18px;
    padding: 20px;
    height: 100%;
}

.left-panel h2 {
    text-align: center;
}

.right-panel {
    background: white;
    border-radius: 18px;
    padding: 20px;
}

.start-btn {
    display: block;
    width: 100%;
    background: #a64d91;
    font-size: 17px;
    padding: 15px;
}

#quizArea {
    display: none;
}

.food {
    background: #fff0f7;
}

@media (max-width: 650px) {
    .game-layout {
        grid-template-columns: 1fr;
    }
}
</style>
</head>

<body>
<div class="container">

<!-- ข้อมูลแมว -->
<div class="card">
    <h2 style="text-align:center">
        🐾 ยินดีต้อนรับสู่โลกของมะลิ
    </h2>

    <div class="cat" id="cat">😿</div>

    <h2 style="text-align:center" id="catName">
        มะลิหิวมาก
    </h2>

    <p style="text-align:center" id="catMood">
        มะลิกำลังรอเล่นกับคุณ!
    </p>

    <div class="info">
        <div>🪙 เหรียญ: <span id="coins">0</span></div>
        <div>❤️ ความสุข: <span id="happiness">0</span>/100</div>
        <div>⭐ คะแนน: <span id="score">0</span></div>
    </div>
</div>

<!-- วิธีเล่นและแบบทดสอบ -->
<div class="card">
<div class="game-layout">

    <!-- กรอบฝั่งซ้าย -->
    <div class="left-panel">
        <h2>📖 วิธีเล่น</h2>

        <p>1. กดปุ่มเริ่มทำแบบทดสอบเพื่อเริ่มเกม</p>

        <p>2. มีเวลา 1 นาทีในการทำแบบทดสอบทั้งหมด 10 ข้อ</p>

        <p>3. ตอบถูก 1 ข้อ รับ 10 คะแนน และ 10 เหรียญ</p>

        <p>4. ตอบผิด ความสุขของแมวลดลง 10 หน่วย</p>

        <p>5. หากตอบผิด จะไม่แสดงเฉลย สามารถจ่าย 10 เหรียญเพื่อดูเฉลยได้</p>

        <p>6. นำเหรียญไปซื้ออาหารให้มะลิเพิ่มความสุข</p>

        <p>7. หากหมดเวลา แบบทดสอบจะสิ้นสุดทันที</p>

        <hr>

        <p style="text-align:center">
            🐱 ช่วยกันทำให้มะลิมีความสุขเต็ม 100 นะ!
        </p>
    </div>

    <!-- กรอบฝั่งขวา -->
    <div class="right-panel">
        <h2>📚 แบบทดสอบฟิสิกส์</h2>

        <div id="timer">⏱️ 01:00</div>

        <button class="start-btn"
            id="startBtn"
            onclick="startQuiz()">
            ▶ เริ่มทำแบบทดสอบ
        </button>

        <div id="quizArea">
            <p id="progress">ข้อที่ 1 / 10</p>

            <h3 id="question"></h3>

            <div id="answers"></div>

            <p id="message"></p>

            <button id="revealBtn"
                onclick="revealAnswer()"
                style="display:none;background:#e3a33b">
                💡 ดูเฉลย (10 เหรียญ)
            </button>

            <button onclick="nextQuestion()"
                id="nextBtn"
                style="display:none">
                ข้อต่อไป ➜
            </button>
        </div>

        <p class="small">
            เมื่อเริ่มแล้วต้องทำให้เสร็จภายในเวลาที่กำหนด
        </p>
    </div>

</div>
</div>

<!-- ร้านอาหาร -->
<div class="card">
    <h2>🍖 ร้านอาหารของมะลิ</h2>

    <p>นำเหรียญมาแลกอาหารให้มะลิ</p>

    <button class="food" onclick="feed(5,'นม','🥛')">
        🥛 ซื้อนม (5 เหรียญ)
    </button>

    <button class="food" onclick="feed(10,'ปลา','🐟')">
        🐟 ซื้อปลา (10 เหรียญ)
    </button>

    <button class="food" onclick="feed(20,'ไก่','🍗')">
        🍗 ซื้อไก่ (20 เหรียญ)
    </button>

    <p id="feedMessage"></p>
</div>

<!-- สูตรฟิสิกส์ -->
<div class="card">
    <h2>📖 สูตรฟิสิกส์ที่ควรรู้</h2>

    <p><b>1. อัตราเร็วเฉลี่ย</b> = ระยะทาง / เวลา</p>
    <p><b>2. ความเร็วเฉลี่ย</b> = การกระจัด / เวลา</p>
    <p><b>3. ความเร่ง</b> = (ความเร็วปลาย - ความเร็วต้น) / เวลา</p>
    <p><b>4. สมการความเร็ว</b> v = u + at</p>
    <p><b>5. สมการการกระจัด</b> s = ut + ½at²</p>
    <p><b>6. สมการความเร็วและการกระจัด</b> v² = u² + 2as</p>
</div>

<!-- รีเซ็ตเกม -->
<div class="card">
    <h2>💾 ข้อมูลเกม</h2>

    <p class="small">
        ข้อมูลจะถูกบันทึกไว้ในเบราว์เซอร์เครื่องนี้
    </p>

    <button onclick="resetGame()">
        รีเซ็ตข้อมูลเกม
    </button>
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
let quizStarted = false;
let quizEnded = false;
let timer = 60;
let timerInterval = null;
let lastWasCorrect = false;
let catTimeout = null;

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

function updateTimer() {
    let minutes = Math.floor(timer / 60);
    let seconds = timer % 60;

    document.getElementById("timer").textContent =
        "⏱️ " +
        String(minutes).padStart(2,"0") + ":" +
        String(seconds).padStart(2,"0");
}

function startQuiz() {

    clearInterval(timerInterval);

    current = 0;
    timer = 60;
    answered = false;
    quizStarted = true;
    quizEnded = false;

    document.getElementById("quizArea").style.display = "block";

    document.getElementById("startBtn").disabled = true;
    document.getElementById("startBtn").textContent = "กำลังทำแบบทดสอบ...";

    document.getElementById("message").textContent = "";

    updateTimer();
    showQuestion();

    timerInterval = setInterval(function() {

        timer--;
        updateTimer();

        if (timer <= 0) {
            finishQuiz("หมดเวลา! คุณทำแบบทดสอบไม่ทัน");
        }

    }, 1000);
}

function showQuestion() {

    answered = false;
    lastWasCorrect = false;

    document.getElementById("progress").textContent =
        "ข้อที่ " + (current + 1) + " / " + questions.length;

    document.getElementById("question").textContent =
        questions[current].q;

    document.getElementById("message").textContent = "";

    document.getElementById("nextBtn").style.display = "none";
    const revealBtn = document.getElementById("revealBtn");
    revealBtn.style.display = "none";
    revealBtn.disabled = false;
    revealBtn.textContent = "💡 ดูเฉลย (10 เหรียญ)";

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

    if (!quizStarted || quizEnded || answered) return;

    answered = true;

    const q = questions[current];
    const buttons = document.querySelectorAll(".answer");

    if (i === q.c) {

        lastWasCorrect = true;

        score += 10;
        coins += 10;

        document.getElementById("message").textContent =
            "🎉 ถูกต้อง! +10 คะแนน และ +10 เหรียญ";

        buttons[i].style.background = "#b9edc7";

    } else {

        lastWasCorrect = false;

        happiness -= 10;

        document.getElementById("message").textContent =
            "❌ คำตอบไม่ถูกต้อง! ความสุขของมะลิลดลง 10 หน่วย";

        buttons[i].style.background = "#ffc5c5";

        // แสดงปุ่มซื้อเฉลย
        document.getElementById("revealBtn").style.display =
            "inline-block";
    }

    buttons.forEach(btn => {
        btn.disabled = true;
    });

    update();

    document.getElementById("nextBtn").style.display =
        "inline-block";
}

function revealAnswer() {

    if (!answered || lastWasCorrect) return;

    if (coins < 10) {

        document.getElementById("message").textContent =
            "🪙 เหรียญไม่เพียงพอ ต้องใช้ 10 เหรียญในการดูเฉลย";

        return;
    }

    coins -= 10;

    const q = questions[current];

    document.getElementById("message").textContent =
        "💡 เฉลย: " + q.a[q.c] + " | " + q.e;

    document.getElementById("revealBtn").disabled = true;
    document.getElementById("revealBtn").textContent =
        "ดูเฉลยแล้ว";

    update();
}

function nextQuestion() {

    if (!answered || quizEnded) return;

    current++;

    if (current >= questions.length) {

        finishQuiz("🏆 ยินดีด้วย! คุณทำแบบทดสอบครบทั้ง 10 ข้อแล้ว");

        return;
    }

    showQuestion();
}

function finishQuiz(reason) {

    if (quizEnded) return;

    clearInterval(timerInterval);

    quizEnded = true;
    quizStarted = false;

    document.getElementById("question").textContent = reason;

    document.getElementById("answers").innerHTML =
        "<h3>คะแนนสะสม: " + score + " คะแนน</h3>";

    document.getElementById("message").textContent =
        "สามารถกดทำแบบทดสอบอีกครั้งเพื่อเริ่มเกมใหม่ได้";

    document.getElementById("nextBtn").style.display = "none";
    document.getElementById("revealBtn").style.display = "none";

    document.getElementById("startBtn").disabled = false;
    document.getElementById("startBtn").textContent =
        "🔄 ทำแบบทดสอบอีกครั้ง";
}

function feed(price, foodName, emoji) {

    const msg = document.getElementById("feedMessage");

    if (coins < price) {

        msg.textContent =
            "เหรียญไม่พอ! ลองทำแบบทดสอบก่อนนะ 🥺";

        return;
    }

    if (happiness >= 100) {

        msg.textContent = "มะลิมีความสุขเต็ม 100 แล้ว! ❤️";

        return;
    }

    coins -= price;

    happiness = Math.min(100, happiness + price);

    // แสดงแมวกินอาหารที่ซื้อ
    document.getElementById("cat").textContent =
        "😻" + emoji;

    document.getElementById("catName").textContent =
        "มะลิกำลังกิน" + foodName;

    document.getElementById("catMood").textContent =
        "ง่ำ ๆ ขอบคุณสำหรับ" + foodName + "นะ!";

    msg.textContent =
        "❤️ มะลิกำลังกิน" + foodName +
        " ความสุขเพิ่มขึ้น " + price + " หน่วย";

    update();

    // ยกเลิกเวลาจากการให้อาหารครั้งก่อน
    clearTimeout(catTimeout);

    // หากความสุขยังไม่เต็ม ให้กลับไปหน้าเศร้า
    catTimeout = setTimeout(function() {

        if (happiness < 100) {

            document.getElementById("cat").textContent = "😿";

            document.getElementById("catName").textContent =
                "มะลิยังอยากกินอีก";

            document.getElementById("catMood").textContent =
                "มะลิกำลังรออาหารมื้อต่อไป";

        } else {

            document.getElementById("cat").textContent = "😻";

            document.getElementById("catName").textContent =
                "มะลิมีความสุขเต็ม 100 แล้ว!";

            document.getElementById("catMood").textContent =
                "ขอบคุณที่ดูแลมะลินะ ❤️";
        }

    }, 2000);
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

</script>
</body>
</html>
"""

components.html(game, height=2200, scrolling=True)
