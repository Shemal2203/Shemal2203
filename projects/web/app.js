"use strict";

const intro = document.querySelector("#intro");
const controls = document.querySelector("#controls");
const result = document.querySelector("#result");
const status = document.querySelector("#status");
const activeView = location.pathname.split("/")[1] || "copilot";
const usd = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
const integer = new Intl.NumberFormat("en-US");
const percent = (p) => (p * 100).toFixed(1) + "%";

function el(tag, content, className) {
  const node = document.createElement(tag);
  if (content !== undefined) node.textContent = content;
  if (className) node.className = className;
  return node;
}

function section(title, caption) {
  const panel = el("section", undefined, "panel");
  const heading = el("div", undefined, "section-top");
  heading.append(el("h2", title));
  if (caption) heading.append(el("span", caption, "note"));
  panel.append(heading);
  return panel;
}

function metricCards(entries) {
  const grid = el("section", undefined, "metrics");
  for (const [label, value] of entries) {
    const card = el("dl", undefined, "panel metric");
    card.append(el("dt", label), el("dd", value));
    grid.append(card);
  }
  return grid;
}

function table(headers, rows, numberColumns = []) {
  const wrap = el("div", undefined, "table-wrap");
  const output = el("table");
  const header = output.createTHead().insertRow();
  for (const [index, name] of headers.entries()) {
    const item = el("th", name, numberColumns.includes(index) ? "number" : undefined);
    item.scope = "col";
    header.append(item);
  }
  const body = output.createTBody();
  for (const values of rows) {
    const row = body.insertRow();
    for (const [index, value] of values.entries()) {
      row.append(el("td", value, numberColumns.includes(index) ? "number" : undefined));
    }
  }
  wrap.append(output);
  return wrap;
}

function bars(rows, format) {
  const chart = el("div", undefined, "chart");
  const max = Math.max(1e-9, ...rows.map((row) => row.value));
  for (const { label, value } of rows) {
    const row = el("div", undefined, "bar-row");
    const track = el("span", undefined, "bar-track");
    const bar = el("span", undefined, "bar");
    bar.style.width = Math.max(0, value / max * 100) + "%";
    track.setAttribute("aria-hidden", "true");
    track.append(bar);
    row.append(el("span", label), track, el("span", format(value), "bar-value"));
    chart.append(row);
  }
  return chart;
}

function downloadButton(filename, rows) {
  const button = el("button", "Download CSV");
  button.type = "button";
  button.addEventListener("click", () => {
    const fields = Object.keys(rows[0]);
    const quote = (value) => '"' + String(value ?? "").replaceAll('"', '""') + '"';
    const csv = [fields, ...rows.map((row) => fields.map((field) => row[field]))]
      .map((row) => row.map(quote).join(",")).join("\r\n");
    const file = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" }));
    const link = el("a");
    link.href = file;
    link.download = filename;
    link.click();
    setTimeout(() => URL.revokeObjectURL(file), 1000);
  });
  return button;
}

async function api(path, options) {
  const response = await fetch(path, options);
  const data = await response.json();
  if (!response.ok) {
    throw new Error(typeof data.detail === "string" ? data.detail : "Check the selected input.");
  }
  return data;
}

let activeRequest = 0;
let cleanupChart = () => {};

async function load(request, render) {
  const requestId = ++activeRequest;
  result.setAttribute("aria-busy", "true");
  status.classList.remove("error");
  status.textContent = "Loading…";
  try {
    const data = await request();
    if (requestId !== activeRequest) return;
    cleanupChart();
    cleanupChart = () => {};
    result.replaceChildren();
    render(data);
    status.textContent = "Results updated.";
  } catch (error) {
    if (requestId !== activeRequest) return;
    status.classList.add("error");
    status.textContent = error.message;
    cleanupChart();
    cleanupChart = () => {};
    result.replaceChildren();
  } finally {
    if (requestId === activeRequest) result.setAttribute("aria-busy", "false");
  }
}

function field(text, control, className) {
  const label = el("label", text, className);
  label.append(control);
  return label;
}

function numberInput(defaultValue, min, max) {
  const input = el("input");
  input.type = "number";
  input.min = min;
  input.max = max;
  input.value = defaultValue;
  input.required = true;
  return input;
}

function submit(label) {
  const button = el("button", label, "primary");
  button.type = "submit";
  return button;
}

function renderCopilot(data) {
  const format = { USD: usd.format, "%": (value) => value.toFixed(1) + "%", count: integer.format }[data.unit];
  const panel = section(data.metric, data.scope);
  if (data.rows.length === 1) {
    result.append(metricCards([[data.metric, format(data.rows[0].value)]]));
  } else {
    panel.append(bars(data.rows, format));
  }
  panel.append(el("p", [data.mode, data.intent.segment].filter(Boolean).join(" · "), "note"));
  const details = el("details");
  details.append(el("summary", "Query details"), el("pre", data.sql + "\n\nParameters: " + JSON.stringify(data.parameters)));
  panel.append(details);
  result.append(panel);
}

function copilotView(config) {
  const form = el("form");
  const input = el("input");
  input.required = true;
  input.maxLength = 400;
  input.value = config.examples[0];
  form.append(field("Question", input, "grow"), submit("Run query"));
  const examples = el("div", undefined, "toolbar");
  for (const question of config.examples) {
    const suggestion = el("button", question, "example");
    suggestion.type = "button";
    suggestion.addEventListener("click", () => {
      input.value = question;
      form.requestSubmit();
    });
    examples.append(suggestion);
  }
  const run = () => load(() => api("/api/copilot", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question: input.value }),
  }), renderCopilot);
  form.addEventListener("submit", (event) => { event.preventDefault(); run(); });
  controls.append(form, examples);
  if (config.model_enabled) controls.append(el("span", "Questions are sent to the configured OpenAI model for intent classification.", "note"));
  run();
}

function drawForecast(canvas, data) {
  const context = canvas.getContext("2d");
  const ratio = window.devicePixelRatio || 1;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (!width || !height) return;
  canvas.width = width * ratio;
  canvas.height = height * ratio;
  context.scale(ratio, ratio);
  const history = data.history;
  const forecast = data.forecast;
  const total = history.length + forecast.length;
  const left = 62;
  const right = width - 14;
  const bottom = height - 35;
  const top = 16;
  const values = [
    ...history.map((row) => row.actual),
    ...forecast.flatMap((row) => [row.low, row.high, row.scenario]),
  ];
  const spread = Math.max(...values) - Math.min(...values);
  const min = Math.max(0, Math.min(...values) - spread * .12);
  const max = Math.max(...values) + spread * .12;
  const x = (index) => left + index * (right - left) / (total - 1);
  const y = (value) => bottom - (value - min) * (bottom - top) / (max - min);
  const boundary = (x(history.length - 1) + x(history.length)) / 2;
  context.fillStyle = "#f0f6f8";
  context.fillRect(boundary, top, right - boundary, bottom - top);
  context.font = "11px system-ui";
  for (let tick = 0; tick <= 4; tick++) {
    const amount = min + (max - min) * tick / 4;
    context.strokeStyle = "#dbe5ee";
    context.beginPath();
    context.moveTo(left, y(amount));
    context.lineTo(right, y(amount));
    context.stroke();
    context.fillStyle = "#50647d";
    context.textAlign = "right";
    context.fillText("$" + Math.round(amount / 1000) + "k", left - 8, y(amount) + 4);
  }

  context.beginPath();
  forecast.forEach((row, index) => {
    const position = x(history.length + index);
    if (index === 0) context.moveTo(position, y(row.high));
    else context.lineTo(position, y(row.high));
  });
  for (let index = forecast.length - 1; index >= 0; index--) {
    context.lineTo(x(history.length + index), y(forecast[index].low));
  }
  context.closePath();
  context.fillStyle = "#a7ddd7";
  context.fill();

  function line(values, offset, color, dash) {
    context.strokeStyle = color;
    context.lineWidth = 2.5;
    context.setLineDash(dash);
    context.beginPath();
    values.forEach((value, index) => {
      if (index === 0) context.moveTo(x(offset), y(value));
      else context.lineTo(x(offset + index), y(value));
    });
    context.stroke();
    context.setLineDash([]);
  }

  line(history.map((row) => row.actual), 0, "#253958", []);
  line([history.at(-1).actual, ...forecast.map((row) => row.scenario)], history.length - 1, "#106f69", [6, 4]);
  context.fillStyle = "#50647d";
  context.textAlign = "center";
  const labels = [...history, ...forecast].map((row) => row.month);
  const ticks = width < 500 ? [0, 12, 24] : [0, 6, 12, 18, 24];
  for (const index of ticks) context.fillText(labels[index], x(index), bottom + 18);
}

function renderForecast(data) {
  const total = data.forecast.reduce((sum, row) => sum + row.scenario, 0);
  result.append(metricCards([
    ["Six-month scenario", usd.format(total)],
    ["Holdout WAPE", percent(data.holdout_wape)],
    ["Seasonal naive WAPE", percent(data.baseline_wape)],
  ]));
  const panel = section(data.segment + " revenue", data.method + " · USD");
  const canvas = el("canvas");
  canvas.setAttribute("role", "img");
  canvas.setAttribute("aria-label", "Monthly historical revenue and six-month forecast with uncertainty. Forecast values follow in the table.");
  const legend = el("div", undefined, "legend");
  for (const [text, color] of [["Actual", "#253958"], ["Scenario", "#106f69"], ["Validation residual band", "#a7ddd7"]]) {
    const item = el("span", text);
    item.style.setProperty("--swatch", color);
    legend.append(item);
  }
  const chart = el("div", undefined, "chart");
  chart.append(canvas);
  panel.append(legend, chart);
  const estimates = section("Forecast detail", "Planning range from rolling backtest residuals");
  estimates.querySelector(".section-top").append(downloadButton("revenue-forecast.csv", data.forecast));
  estimates.append(table(["Month", "Base", "Scenario", "Low", "High"], data.forecast.map(
    (row) => [row.month, usd.format(row.base), usd.format(row.scenario), usd.format(row.low), usd.format(row.high)]
  ), [1, 2, 3, 4]));
  const evaluation = el("details");
  evaluation.append(el("summary", "Holdout detail and model selection"), el("p",
    data.folds + " rolling validation folds selected the model. The holdout covers " +
    data.holdout[0].month + " to " + data.holdout.at(-1).month + ". WAPE is absolute error divided by total actual revenue."
  ), table(["Model", "Validation MAE"], Object.entries(data.validation_mae).map(
    ([model, value]) => [model, usd.format(value)]
  ), [1]), table(["Month", "Actual", "Selected model", "Seasonal naive"], data.holdout.map(
    (row) => [row.month, usd.format(row.actual), usd.format(row.estimate), usd.format(row.baseline)]
  ), [1, 2, 3]));
  estimates.append(evaluation);
  result.append(panel, estimates);
  const observer = new ResizeObserver(() => drawForecast(canvas, data));
  observer.observe(canvas);
  cleanupChart = () => observer.disconnect();
}

function forecastView(config) {
  const form = el("form");
  const segment = el("select");
  for (const name of config.segments) segment.append(el("option", name));
  segment.value = "Growth";
  const scenario = numberInput(0, -30, 30);
  form.append(field("Segment", segment), field("Scenario shift (%)", scenario), submit("Update forecast"));
  const run = () => {
    const query = new URLSearchParams({ segment: segment.value, scenario: scenario.value });
    return load(() => api("/api/forecast?" + query), renderForecast);
  };
  form.addEventListener("submit", (event) => { event.preventDefault(); run(); });
  controls.append(form);
  run();
}

function renderChurn(data) {
  result.append(metricCards([
    ["Historical outreach precision", percent(data.precision_at_budget)],
    ["Historical churn captured", percent(data.recall_at_budget)],
    ["Lift over base churn rate", data.lift_at_budget.toFixed(2) + "×"],
  ]));
  const queue = section("Retention queue", data.scoring_month + " · " + data.queue.length + " of " + integer.format(data.current_accounts) + " active accounts");
  queue.querySelector(".section-top").append(downloadButton("churn-retention-queue.csv", data.queue));
  queue.append(el("p", "Queued monthly recurring revenue: " + usd.format(data.queue_mrr) + ". Risk applies to the following month."));
  queue.append(table(["Account", "Risk", "Monthly revenue", "Billing", "Top risk signal"], data.queue.slice(0, 20).map(
    (row) => [row.account, percent(row.risk), usd.format(row.mrr), row.plan, row.signal]
  ), [1, 2]));
  if (data.queue.length > 20) queue.append(el("p", "Showing the first 20 accounts. The CSV contains the full queue.", "note"));
  const validation = section("Out-of-time validation", data.holdout_start + " to " + data.holdout_end + " · " + integer.format(data.holdout_snapshots) + " account snapshots");
  validation.append(table(["Measure", "Result"], [
    ["Average precision · logistic regression", percent(data.average_precision)],
    ["Average precision · inactivity benchmark", percent(data.inactivity_average_precision)],
    ["Baseline churn rate", percent(data.prevalence)],
    ["Brier score", data.brier_score.toFixed(3)],
  ], [1]));
  validation.append(el("p", "Precision by month at the selected contact capacity", "note"),
    bars(data.by_month.map((row) => ({ label: row.month, value: row.precision })), percent));
  result.append(queue, validation);
}

function churnView() {
  const form = el("form");
  const budget = numberInput(10, 1, 30);
  form.append(field("Contact capacity (% of active accounts)", budget), submit("Update queue"));
  const run = () => load(() => api("/api/churn?budget=" + encodeURIComponent(budget.value)), renderChurn);
  form.addEventListener("submit", (event) => { event.preventDefault(); run(); });
  controls.append(form);
  run();
}

const pages = {
  copilot: ["AI Analytics Copilot", "Ask a question about revenue, orders or gross margin. Inspect the query and its date range alongside the result.", copilotView],
  forecast: ["Enterprise Revenue Forecasting", "Compare a six-month outlook with recent actuals, test a planning scenario and review forecast error on held-out months.", forecastView],
  churn: ["Customer Churn Intelligence", "Rank subscription accounts by next-month churn risk and see how many historical churners a limited outreach queue would have captured.", churnView],
};

async function start() {
  const [title, description, init] = pages[activeView] || pages.copilot;
  document.title = title + " · Shemal Dave";
  const active = document.querySelector('[data-view="' + activeView + '"]');
  if (active) active.setAttribute("aria-current", "page");
  intro.append(el("h1", title), el("p", description));
  try {
    init(await api("/api/config"));
  } catch (error) {
    status.classList.add("error");
    status.textContent = error.message;
    result.setAttribute("aria-busy", "false");
  }
}

start();
