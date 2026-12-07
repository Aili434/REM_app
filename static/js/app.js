const appState = {
  points: 120,
  quote: null,
  recipes: [],
  events: [],
  mindsets: [],
  posts: [],
  rewards: [],
  exchanges: [],
  analytics: null,
};

function showToast(message) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.classList.remove("hidden");
  clearTimeout(window.__toastTimer);
  window.__toastTimer = setTimeout(() => {
    toast.classList.add("hidden");
  }, 2600);
}

function switchView(viewName) {
  document.querySelectorAll(".view-panel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === `view-${viewName}`);
  });
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === viewName);
  });
}

function renderPoints() {
  document.getElementById("points-display").textContent = `${appState.points} pt`;
  document.getElementById("exchange-points-display").textContent = `${appState.points} pt`;
}

function renderQuote() {
  if (!appState.quote) return;
  document.getElementById("daily-quote-text").textContent = appState.quote.text;
  document.getElementById("daily-quote-author").textContent = `— ${appState.quote.author}`;
}

function renderAnalytics(analytics) {
  if (!analytics) return;
  document.getElementById("analytics-total").textContent = analytics.totalCount;
  document.getElementById("analytics-top").textContent = analytics.topPattern;

  const barsEl = document.getElementById("analytics-bars");
  barsEl.innerHTML = analytics.breakdown
    .map(
      (row) => `
      <div class="bar-row">
        <div class="bar-label-line">
          <span>${row.pattern}</span>
          <span>${row.count}件（${row.percent}%）</span>
        </div>
        <div class="bar-track">
          <div class="bar-fill" style="width: ${row.percent}%;"></div>
        </div>
      </div>
    `
    )
    .join("");
}

function renderRecipes() {
  const el = document.getElementById("recipes-list");
  el.innerHTML = appState.recipes
    .map(
      (r) => `
      <article class="item-card">
        <div class="card-top">
          <span class="tag-pill">${r.tag}</span>
          <span>${r.time}</span>
        </div>
        <h4>${r.title}</h4>
        <p>${r.summary}</p>
        <div class="recipe-meta">
          <strong>材料目安：</strong>${r.ingredients}
        </div>
        <p style="margin-bottom:0; font-size:13px;">💡 ${r.point_tip}</p>
      </article>
    `
    )
    .join("");
}

function renderEvents() {
  const el = document.getElementById("events-list");
  el.innerHTML = appState.events
    .map(
      (ev) => `
      <article class="item-card">
        <div class="card-top">
          <span class="tag-pill pill-pink">${ev.category}</span>
          <span>${ev.schedule}</span>
        </div>
        <h4>${ev.title}</h4>
        <p class="muted" style="font-size:13px; margin-bottom:8px;">場所：${ev.place}</p>
        <p style="margin-bottom:0;">${ev.description}</p>
      </article>
    `
    )
    .join("");
}

function renderMindsets() {
  const el = document.getElementById("mindset-list");
  el.innerHTML = appState.mindsets
    .map(
      (m) => `
      <article class="item-card">
        <div class="card-top">
          <span class="tag-pill pill-purple">${m.theme}</span>
        </div>
        <h4>${m.title}</h4>
        <p>${m.summary}</p>
        <div class="recipe-meta" style="margin-bottom:0;">
          <strong>今日のミニワーク：</strong>${m.action}
        </div>
      </article>
    `
    )
    .join("");
}

function renderPosts() {
  const el = document.getElementById("posts-list");
  el.innerHTML = appState.posts
    .map(
      (post) => `
      <article class="item-card">
        <div class="card-top">
          <span class="tag-pill">${post.category}</span>
          <span>+${post.earnedPoints} pt</span>
        </div>
        <h4>${post.title}</h4>
        <p>${post.comment}</p>
        <div class="card-top" style="margin-bottom:0;">
          <span>${post.user}</span>
          <span>${post.createdAt}</span>
        </div>
      </article>
    `
    )
    .join("");
}

function renderRewards() {
  const rewardsEl = document.getElementById("rewards-list");
  rewardsEl.innerHTML = appState.rewards
    .map((reward) => {
      const canAfford = appState.points >= reward.cost;
      return `
        <article class="item-card">
          <div class="card-top">
            <span class="tag-pill pill-pink">${reward.cost} pt</span>
            <span>${canAfford ? "交換可能" : "ポイント不足"}</span>
          </div>
          <h4>${reward.title}</h4>
          <p>${reward.note}</p>
          <button
            class="primary-btn"
            type="button"
            data-reward-id="${reward.id}"
            ${canAfford ? "" : "disabled"}
          >
            ${reward.cost} pt で交換する
          </button>
        </article>
      `;
    })
    .join("");

  rewardsEl.querySelectorAll("button[data-reward-id]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const res = await fetch("/api/exchange", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reward_id: btn.dataset.rewardId }),
      });
      const data = await res.json();
      if (!res.ok) {
        showToast(data.error || "交換できませんでした");
        return;
      }
      appState.points = data.points;
      appState.exchanges = data.exchanges;
      renderPoints();
      renderRewards();
      renderExchanges();
      showToast(`「${data.exchange.title}」と交換しました！`);
    });
  });
}

function renderExchanges() {
  const historyEl = document.getElementById("exchange-history-list");
  if (!appState.exchanges.length) {
    historyEl.innerHTML = `<p class="muted" style="margin:0;">まだ交換履歴はありません。</p>`;
    return;
  }
  historyEl.innerHTML = appState.exchanges
    .map(
      (ex) =>
        `<div>・${ex.exchangedAt} — <strong>${ex.title}</strong>（-${ex.cost} pt）</div>`
    )
    .join("");
}

async function loadState() {
  const res = await fetch("/api/state");
  const data = await res.json();
  appState.points = data.points;
  appState.quote = data.quote;
  appState.recipes = data.recipes;
  appState.events = data.events;
  appState.mindsets = data.mindsets;
  appState.posts = data.posts;
  appState.rewards = data.rewards;
  appState.exchanges = data.exchanges;
  appState.analytics = data.analytics;

  renderPoints();
  renderQuote();
  renderAnalytics(appState.analytics);
  renderRecipes();
  renderEvents();
  renderMindsets();
  renderPosts();
  renderRewards();
  renderExchanges();
}

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });

  document.querySelectorAll("[data-view-link]").forEach((link) => {
    link.addEventListener("click", (e) => {
      e.preventDefault();
      switchView(link.dataset.viewLink);
    });
  });

  document.querySelectorAll("[data-jump]").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.jump));
  });

  document.getElementById("re-positive-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const text = document.getElementById("re-positive-input").value;
    const res = await fetch("/api/re-positive", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    const data = await res.json();
    document.getElementById("result-pattern").textContent = `思考パターン：${data.pattern}`;
    document.getElementById("result-empathy").textContent = data.empathy;
    document.getElementById("result-reframe").textContent = data.reframe;
    document.getElementById("result-hint").textContent = data.hint;
    document.getElementById("re-positive-result").classList.remove("hidden");
    renderAnalytics(data.analytics);
  });

  document.getElementById("post-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const category = document.getElementById("post-category").value;
    const title = document.getElementById("post-title").value;
    const comment = document.getElementById("post-comment").value;

    const res = await fetch("/api/posts", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ category, title, comment }),
    });
    const data = await res.json();
    if (res.ok) {
      appState.posts.unshift(data.post);
      appState.points = data.points;
      e.target.reset();
      renderPoints();
      renderPosts();
      renderRewards();
      showToast(`記録完了！+${data.post.earnedPoints} pt 獲得しました`);
    }
  });

  loadState();
});
