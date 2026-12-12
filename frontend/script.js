
/* ==============================
   PC CLEANER - JAVASCRIPT
================================ */

document.addEventListener("DOMContentLoaded", () => {

    const scanButton = document.getElementById("scanButton");

    const tempSize = document.getElementById("tempSize");
    const recycleSize = document.getElementById("recycleSize");

    const freeSpace = document.getElementById("freeSpace");
    const totalSpace = document.getElementById("totalSpace");
    const usedSpace = document.getElementById("usedSpace");
    const diskProgress = document.getElementById("diskProgress");

    // Scan button

    scanButton.addEventListener("click", async () => {

        scanButton.disabled = true;
        scanButton.textContent = "SCANNING...";

        tempSize.textContent = "Scanning...";
        recycleSize.textContent = "Scanning...";

        try {
            if (window.pywebview && window.pywebview.api) {
                const result = await window.pywebview.api.scan_junk();

                tempSize.textContent = result.temporary_files;
                recycleSize.textContent = result.recycle_bin;
            } else {
                tempSize.textContent = "Backend not connected";
                recycleSize.textContent = "Backend not connected";
            }

        } catch (error) {
            console.error("Scan error:", error);

            tempSize.textContent = "Scan failed";
            recycleSize.textContent = "Scan failed";

        } finally {
            scanButton.disabled = false;
            scanButton.innerHTML = '<span class="scan-icon">⌕</span> SCAN FOR JUNK';
        }

    });

    // Disk information

    async function loadDiskInformation() {

        try {
            const disk = await window.pywebview.api.get_disk_info();

            if (disk.error) {
                throw new Error(disk.error);
            }

            freeSpace.textContent = disk.free + " GB";
            totalSpace.textContent = disk.total + " GB";
            usedSpace.textContent = "Used: " + disk.used + " GB";

            diskProgress.style.width = disk.used_percent + "%";

        } catch (error) {
            console.error("Disk information error:", error);

            freeSpace.textContent = "Unavailable";
            totalSpace.textContent = "Unavailable";
            usedSpace.textContent = "Could not load disk information";
        }

    }

    // Wait for PyWebView API

    window.addEventListener("pywebviewready", () => {
        loadDiskInformation();
    });

});
