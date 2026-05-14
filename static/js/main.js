document.addEventListener("DOMContentLoaded", () => {
    initRevealAnimations();
    initQualitySelector();
    initUrlPreview();
    initRefreshButton();
    initDownloadForm();
  });
  
  function initRevealAnimations() {
    const revealEls = document.querySelectorAll(".reveal");
  
    revealEls.forEach((el, index) => {
      setTimeout(() => {
        el.classList.add("show");
      }, 120 * index);
    });
  }
  
  function initQualitySelector() {
    const options = document.querySelectorAll(".quality-option");
    const hiddenInput = document.getElementById("audio_quality");
    const defaultQuality = hiddenInput.value;
  
    options.forEach((option) => {
      option.addEventListener("click", () => {
        options.forEach((btn) => btn.classList.remove("active"));
        option.classList.add("active");
        hiddenInput.value = option.dataset.value;
      });
    });
  
    setQuality(defaultQuality);
  }
  
  function setQuality(value) {
    const options = document.querySelectorAll(".quality-option");
    const hiddenInput = document.getElementById("audio_quality");
  
    options.forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.value === value);
    });
  
    hiddenInput.value = value;
  }
  
  function initUrlPreview() {
    const urlInput = document.getElementById("youtube_url");
    let debounceTimer = null;
    let lastPreviewedUrl = "";
  
    urlInput.addEventListener("input", () => {
      const url = urlInput.value.trim();
  
      clearTimeout(debounceTimer);
  
      if (!url) {
        lastPreviewedUrl = "";
        hidePreview();
        hideStatus();
        return;
      }
  
      debounceTimer = setTimeout(async () => {
        if (url === lastPreviewedUrl) {
          return;
        }
  
        await fetchPreview(url);
        lastPreviewedUrl = url;
      }, 450);
    });
  
    urlInput.addEventListener("paste", () => {
      setTimeout(async () => {
        const url = urlInput.value.trim();
  
        if (!url) {
          lastPreviewedUrl = "";
          hidePreview();
          hideStatus();
          return;
        }
  
        await fetchPreview(url);
        lastPreviewedUrl = url;
      }, 120);
    });
  
    window.__resetPreviewState = function () {
      clearTimeout(debounceTimer);
      lastPreviewedUrl = "";
    };
  }
  
  function initRefreshButton() {
    const refreshBtn = document.getElementById("refreshPreviewBtn");
  
    refreshBtn.addEventListener("click", () => {
      resetFormState();
    });
  }
  
  async function fetchPreview(url) {
    if (!url) {
      hidePreview();
      return;
    }
  
    try {
      const response = await fetch("/preview", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ url })
      });
  
      const result = await response.json();
  
      if (result.success) {
        renderPreview(result);
      } else {
        hidePreview();
      }
    } catch (error) {
      hidePreview();
    }
  }
  
  function renderPreview(data) {
    const previewCard = document.getElementById("previewCard");
    const previewThumbnail = document.getElementById("previewThumbnail");
    const previewBadge = document.getElementById("previewBadge");
    const previewDuration = document.getElementById("previewDuration");
    const previewTitle = document.getElementById("previewTitle");
    const previewUploader = document.getElementById("previewUploader");
  
    previewThumbnail.src = data.thumbnail || "";
    previewThumbnail.alt = data.title || "Video thumbnail";
    previewBadge.textContent = data.is_playlist
      ? `Playlist • ${data.video_count} items`
      : "Video";
    previewDuration.textContent = data.duration || "Unknown";
    previewTitle.textContent = data.title || "Untitled";
    previewUploader.textContent = data.uploader || "Unknown channel";
  
    previewCard.classList.remove("visible");
    void previewCard.offsetWidth;
    previewCard.classList.add("visible");
  }
  
  function hidePreview() {
    const previewCard = document.getElementById("previewCard");
    const previewThumbnail = document.getElementById("previewThumbnail");
    const previewDuration = document.getElementById("previewDuration");
    const previewTitle = document.getElementById("previewTitle");
    const previewUploader = document.getElementById("previewUploader");
    const previewBadge = document.getElementById("previewBadge");
  
    previewCard.classList.remove("visible");
    previewThumbnail.src = "";
    previewThumbnail.alt = "Video thumbnail";
    previewBadge.textContent = "Video";
    previewDuration.textContent = "0:00";
    previewTitle.textContent = "Video title";
    previewUploader.textContent = "Channel name";
  }
  
  function initDownloadForm() {
    const form = document.getElementById("downloadForm");
    const submitBtn = form.querySelector(".download-btn");
  
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
  
      const urlInput = document.getElementById("youtube_url");
      const qualityInput = document.getElementById("audio_quality");
  
      const url = urlInput.value.trim();
      const audioQuality = qualityInput.value;
  
      if (!url) {
        showStatus("Please paste a valid YouTube URL.", "error");
        return;
      }
  
      setDownloadState(true);
      showStatus(`Processing your request... (${audioQuality}k)`, "loading");
  
      try {
        const response = await fetch("/download", {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            url: url,
            audio_quality: audioQuality
          })
        });
  
        const result = await response.json();
  
        if (result.success) {
          showSuccessResult(result);
          triggerBrowserDownload(result.download_url);
        } else {
          showStatus(result.message || "Download failed.", "error");
        }
      } catch (error) {
        showStatus("Network error. Please try again.", "error");
      } finally {
        setDownloadState(false);
      }
    });
  }
  
  function setDownloadState(isLoading) {
    const submitBtn = document.querySelector(".download-btn");
    submitBtn.disabled = isLoading;
    submitBtn.querySelector(".btn-text").textContent = isLoading
      ? "Downloading..."
      : "Download MP3";
  }
  
  function showStatus(message, type) {
    const statusBox = document.getElementById("statusBox");
    statusBox.className = `status-box ${type}`;
    statusBox.innerHTML = `<p>${escapeHtml(message)}</p>`;
    statusBox.classList.remove("hidden");
  }
  
  function hideStatus() {
    const statusBox = document.getElementById("statusBox");
    statusBox.classList.add("hidden");
    statusBox.innerHTML = "";
  }
  
  function showSuccessResult(result) {
    const statusBox = document.getElementById("statusBox");
    statusBox.className = "status-box success";
    statusBox.innerHTML = `
      <p><strong>${escapeHtml(result.title || "Download completed")}</strong></p>
      <p>${escapeHtml(result.message || "Your MP3 is ready.")}</p>
      <p>Your browser should start downloading automatically.</p>
      <a class="file-download-link" href="${result.download_url}">
        Click here if the download did not start
      </a>
    `;
    statusBox.classList.remove("hidden");
  }
  
  function triggerBrowserDownload(downloadUrl) {
    const link = document.createElement("a");
    link.href = downloadUrl;
    link.style.display = "none";
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  }
  
  function resetFormState() {
    const urlInput = document.getElementById("youtube_url");
    const qualityInput = document.getElementById("audio_quality");
    const defaultQuality = qualityInput.defaultValue || "192";
  
    urlInput.value = "";
    setQuality(defaultQuality);
    hidePreview();
    hideStatus();
    setDownloadState(false);
  
    if (typeof window.__resetPreviewState === "function") {
      window.__resetPreviewState();
    }
  
    urlInput.focus();
  }
  
  function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, (match) => {
      const escapeMap = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
      };
      return escapeMap[match];
    });
  }