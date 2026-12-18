/**
 * Portfolio behaviour.
 *
 * Content (projects, skills) lives in assets/data/*.json so that adding a
 * project means editing data, not markup. This file only renders that data
 * and wires up three small interactions: theme toggle, mobile menu and
 * project filtering. No framework or build step is needed.
 */
"use strict";

const REPO_URL = "https://github.com/malikshaurya/malikshaurya.github.io";

/** Escape text before inserting it into HTML, so JSON content cannot inject markup. */
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (ch) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[ch]);
}

async function loadJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error(`Could not load ${path}: ${response.status}`);
  return response.json();
}

/* ---------- Rendering ---------- */

function renderSkills(groups) {
  const container = document.getElementById("skills-list");
  container.innerHTML = groups.map((group) => `
    <article class="skill-group">
      <h3>${escapeHtml(group.category)}</h3>
      <ul>${group.items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
    </article>`).join("");
}

function projectCard(project) {
  const tags = project.tags.map((t) => `<li>${escapeHtml(t)}</li>`).join("");
  const codeUrl = `${REPO_URL}/tree/main/${project.path}`;
  return `
    <article class="card" data-tags="${escapeHtml(project.tags.join(" "))}">
      <h3>${escapeHtml(project.title)}</h3>
      <ul class="tags" aria-label="Tags">${tags}</ul>
      <p>${escapeHtml(project.summary)}</p>
      ${project.metric ? `<div class="metric">${escapeHtml(project.metric)}</div>` : ""}
      <div class="card-links">
        <a href="${codeUrl}">Code</a>
        <a href="${codeUrl}#readme">Write-up</a>
      </div>
    </article>`;
}

function renderProjects(projects) {
  document.getElementById("project-grid").innerHTML = projects.map(projectCard).join("");

  // Build filter chips only for tags shared by two or more projects: a tag
  // that matches a single card does not help anyone narrow the list down.
  const counts = new Map();
  projects.flatMap((p) => p.tags).forEach((t) => counts.set(t, (counts.get(t) || 0) + 1));
  const tags = [...counts].filter(([, n]) => n >= 2).map(([t]) => t).sort();
  const bar = document.querySelector(".filter-bar");
  tags.forEach((tag) => {
    const chip = document.createElement("button");
    chip.type = "button";
    chip.className = "chip";
    chip.dataset.filter = tag;
    chip.setAttribute("aria-pressed", "false");
    chip.textContent = tag;
    bar.appendChild(chip);
  });
}

/* ---------- Interactions ---------- */

function setupFilter() {
  const bar = document.querySelector(".filter-bar");
  bar.addEventListener("click", (event) => {
    const chip = event.target.closest(".chip");
    if (!chip) return;
    bar.querySelectorAll(".chip").forEach((c) => {
      const active = c === chip;
      c.classList.toggle("is-active", active);
      c.setAttribute("aria-pressed", String(active));
    });
    const filter = chip.dataset.filter;
    document.querySelectorAll("#project-grid .card").forEach((card) => {
      const match = filter === "all" || card.dataset.tags.split(" ").includes(filter);
      card.hidden = !match;
    });
  });
}

function setupThemeToggle() {
  const root = document.documentElement;
  document.querySelector(".theme-toggle").addEventListener("click", () => {
    const systemDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    const current = root.dataset.theme || (systemDark ? "dark" : "light");
    const next = current === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    localStorage.setItem("theme", next);
  });
}

function setupMobileMenu() {
  const toggle = document.querySelector(".nav-toggle");
  const links = document.getElementById("nav-links");
  toggle.addEventListener("click", () => {
    const open = links.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(open));
  });
  // Close the menu after choosing a section.
  links.addEventListener("click", (event) => {
    if (event.target.tagName === "A") {
      links.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    }
  });
}

/* ---------- Start-up ---------- */

document.addEventListener("DOMContentLoaded", async () => {
  document.getElementById("year").textContent = new Date().getFullYear();
  setupThemeToggle();
  setupMobileMenu();
  setupFilter();
  try {
    const [skills, projects] = await Promise.all([
      loadJson("assets/data/skills.json"),
      loadJson("assets/data/projects.json"),
    ]);
    renderSkills(skills);
    renderProjects(projects);
  } catch (error) {
    // Fail visibly but gracefully: the rest of the page still works.
    console.error(error);
    document.getElementById("project-grid").innerHTML =
      `<p>Projects could not be loaded. Please browse them <a href="${REPO_URL}">on GitHub</a>.</p>`;
  }
});
