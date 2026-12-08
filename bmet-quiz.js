let questions = [];
let currentIndex = 0;
let locked = false;
const questionDiv = document.getElementById("question");
const optionsDiv = document.getElementById("options");
const feedback = document.getElementById("feedback");
const explanation = document.getElementById("quiz-explanation");
const nextButton = document.getElementById("quiz-next");

nextButton.addEventListener("click", () => {
  if (!locked) return;
  currentIndex = (currentIndex + 1) % questions.length;
  showQuestion();
  questionDiv.focus();
});

fetch('data/bmet-questions.json')
  .then(response => {
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return response.json();
  })
  .then(data => {
    questions = shuffleArray(data);
    questions.forEach(q => {
      const shuffled = shuffleArrayWithIndex(q.options, q.answer);
      q.options = shuffled.options;
      q.answer = shuffled.newIndex;
    });
    showQuestion();
  })
  .catch(err => {
    feedback.textContent = "Quiz questions couldn’t be loaded. Try refreshing the page.";
    console.error("Failed to load questions:", err);
  });

function showQuestion() {
  locked = false;
  if (!questions.length) return;
  const q = questions[currentIndex];

  questionDiv.innerText = q.q;
  questionDiv.style.color = "#111";

  if (q.cert) {
    const certLabel = document.createElement("div");
    certLabel.innerText = q.cert;
    certLabel.style.marginTop = "8px";
    certLabel.style.fontSize = "0.75rem";
    certLabel.style.fontWeight = "900";
    certLabel.style.opacity = "0.5";
    certLabel.style.letterSpacing = "0.12em";
    certLabel.style.textTransform = "uppercase";
    questionDiv.appendChild(certLabel);
  }

  optionsDiv.innerHTML = "";

  q.options.forEach((opt, idx) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.innerText = opt;
    btn.style.display = "block";
    btn.style.width = "100%";
    btn.style.margin = "6px 0";
    btn.style.padding = "12px";
    btn.style.borderRadius = "8px";
    btn.style.border = "2px solid #111";
    btn.style.background = "#fff";
    btn.style.color = "#111";
    btn.style.fontWeight = "bold";
    btn.style.cursor = "pointer";
    btn.style.textAlign = "center";
    btn.style.transition = "0.2s";

    btn.addEventListener("mouseover", () => {
      btn.style.background = "#f4f4f4";
      btn.style.borderColor = "#111";
    });
    btn.addEventListener("mouseout", () => {
      btn.style.background = "#fff";
      btn.style.borderColor = "#111";
    });

    btn.onclick = () => checkAnswer(idx);
    optionsDiv.appendChild(btn);
  });

  feedback.textContent = "";
  feedback.className = "";
  explanation.textContent = "";
  explanation.hidden = true;
  nextButton.hidden = true;
}

function checkAnswer(selected) {
  if (locked) return;
  locked = true;

  const q = questions[currentIndex];

  optionsDiv.querySelectorAll("button").forEach(btn => {
    btn.setAttribute("aria-disabled", "true");
    btn.tabIndex = -1;
    btn.style.cursor = "default";
    btn.style.opacity = "0.6";
  });

  const correct = selected === q.answer;
  feedback.textContent = correct ? "Correct!" : `Not quite. Correct answer: ${q.options[q.answer]}`;
  feedback.className = correct ? "correct" : "wrong";

  const rationale = q.explanationReviewed === true && typeof q.explanation === "string"
    ? q.explanation.trim() : "";
  explanation.textContent = rationale;
  explanation.hidden = !rationale;
  nextButton.hidden = false;
}

function shuffleArray(array) {
  return array
    .map(value => ({ value, sort: Math.random() }))
    .sort((a, b) => a.sort - b.sort)
    .map(({ value }) => value);
}

function shuffleArrayWithIndex(array, correctIndex) {
  const indexed = array.map((value, i) => ({ value, originalIndex: i }));
  const shuffled = shuffleArray(indexed);
  const newIndex = shuffled.findIndex(e => e.originalIndex === correctIndex);
  return {
    options: shuffled.map(e => e.value),
    newIndex
  };
}
