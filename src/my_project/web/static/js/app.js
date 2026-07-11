(function () {
  const tableSelect = document.getElementById("table-select");
  const exportBtn = document.getElementById("export-btn");

  const previewTableName = document.getElementById("preview-table-name");
  const previewCount = document.getElementById("preview-count");
  const previewHead = document.getElementById("preview-head");
  const previewBody = document.getElementById("preview-body");

  const progressPanel = document.getElementById("progress-panel");
  const stepRows = document.getElementById("step-rows");
  const successBanner = document.getElementById("success-banner");
  const successFilename = document.getElementById("success-filename");
  const errorBanner = document.getElementById("error-banner");
  const errorTitle = document.getElementById("error-title");

  const historyList = document.getElementById("history-list");

  const STEP_LABELS = ["กำลังเชื่อมต่อฐานข้อมูล", "กำลังดึงข้อมูล", "กำลังสร้างไฟล์ Excel"];

  function renderSteps(activeIndex) {
    stepRows.innerHTML = "";
    STEP_LABELS.forEach((label, i) => {
      const done = i < activeIndex;
      const active = i === activeIndex;

      const row = document.createElement("div");
      row.className = "step-row";

      const icon = document.createElement("div");
      icon.className = "step-icon " + (done ? "done" : active ? "active" : "pending");
      if (done) {
        icon.innerHTML =
          '<svg width="10" height="10" viewBox="0 0 24 24" fill="none"><path d="M5 13l4 4L19 7" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>';
      } else if (active) {
        icon.innerHTML = '<div class="step-spinner"></div>';
      } else {
        icon.innerHTML = '<div class="step-dot"></div>';
      }

      const text = document.createElement("div");
      text.className = "step-label " + (done ? "done" : active ? "active" : "pending");
      text.textContent = label;

      row.appendChild(icon);
      row.appendChild(text);
      stepRows.appendChild(row);
    });
  }

  function hideBanners() {
    successBanner.hidden = true;
    errorBanner.hidden = true;
    progressPanel.hidden = true;
  }

  async function loadPreview(table) {
    previewTableName.textContent = table;
    const res = await fetch("/preview?table=" + encodeURIComponent(table));
    if (!res.ok) {
      previewHead.innerHTML = "";
      previewBody.innerHTML = "";
      previewCount.textContent = "";
      return;
    }
    const data = await res.json();

    previewCount.textContent = "แสดง " + data.rows.length + " จาก " + data.total + " แถว";

    previewHead.innerHTML = "";
    data.columns.forEach((col) => {
      const cell = document.createElement("div");
      cell.textContent = col;
      previewHead.appendChild(cell);
    });
    previewHead.style.gridTemplateColumns = "repeat(" + data.columns.length + ", 1fr)";

    previewBody.innerHTML = "";
    data.rows.forEach((row) => {
      const rowEl = document.createElement("div");
      rowEl.className = "preview-row";
      rowEl.style.gridTemplateColumns = "repeat(" + data.columns.length + ", 1fr)";
      data.columns.forEach((col) => {
        const cell = document.createElement("div");
        cell.textContent = row[col];
        rowEl.appendChild(cell);
      });
      previewBody.appendChild(rowEl);
    });
  }

  async function loadHistory() {
    const res = await fetch("/history");
    if (!res.ok) return;
    const entries = await res.json();

    historyList.innerHTML = "";
    entries.forEach((entry) => {
      const ok = entry.status === "success";

      const item = document.createElement("div");
      item.className = "history-entry";

      const icon = document.createElement("div");
      icon.className = "history-icon " + (ok ? "ok" : "failed");
      icon.innerHTML = ok
        ? '<svg width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M5 13l4 4L19 7" stroke="#1f7a3f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
        : '<svg width="10" height="10" viewBox="0 0 24 24" fill="none"><path d="M6 6l12 12M18 6L6 18" stroke="#b3372f" stroke-width="2.4" stroke-linecap="round"></path></svg>';

      const text = document.createElement("div");
      const fileLine = document.createElement("div");
      fileLine.className = "history-file " + (ok ? "ok" : "failed");
      fileLine.textContent = entry.file_name;
      const detailLine = document.createElement("div");
      detailLine.className = "history-detail";
      detailLine.textContent = entry.detail;
      text.appendChild(fileLine);
      text.appendChild(detailLine);

      item.appendChild(icon);
      item.appendChild(text);
      historyList.appendChild(item);
    });
  }

  function downloadBlob(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  }

  function filenameFromDisposition(header) {
    const match = /filename="?([^"]+)"?/.exec(header || "");
    return match ? match[1] : "export.xlsx";
  }

  async function onExport() {
    const table = tableSelect.value;
    exportBtn.disabled = true;
    tableSelect.disabled = true;
    hideBanners();
    progressPanel.hidden = false;
    renderSteps(0);

    const stepTimer1 = setTimeout(() => renderSteps(1), 400);
    const stepTimer2 = setTimeout(() => renderSteps(2), 900);

    try {
      const formData = new FormData();
      formData.append("table", table);
      const res = await fetch("/export", { method: "POST", body: formData });

      clearTimeout(stepTimer1);
      clearTimeout(stepTimer2);

      if (!res.ok) {
        const data = await res.json().catch(() => ({}));
        progressPanel.hidden = true;
        errorTitle.textContent = data.detail || "เกิดข้อผิดพลาด";
        errorBanner.hidden = false;
        return;
      }

      const filename = filenameFromDisposition(res.headers.get("content-disposition"));
      const blob = await res.blob();
      downloadBlob(blob, filename);

      progressPanel.hidden = true;
      successFilename.textContent = filename;
      successBanner.hidden = false;
    } catch (err) {
      clearTimeout(stepTimer1);
      clearTimeout(stepTimer2);
      progressPanel.hidden = true;
      errorTitle.textContent = "เกิดข้อผิดพลาด";
      errorBanner.hidden = false;
    } finally {
      exportBtn.disabled = false;
      tableSelect.disabled = false;
      loadHistory();
    }
  }

  tableSelect.addEventListener("change", () => loadPreview(tableSelect.value));
  exportBtn.addEventListener("click", onExport);
  document.querySelectorAll("[data-dismiss]").forEach((btn) => {
    btn.addEventListener("click", () => {
      successBanner.hidden = true;
      errorBanner.hidden = true;
    });
  });

  loadPreview(tableSelect.value);
  loadHistory();
})();
