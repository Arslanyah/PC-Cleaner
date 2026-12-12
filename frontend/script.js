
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


    // ==============================
    // SCAN TEMPORARY FILES
    // ==============================

    scanButton.addEventListener("click", async () => {

        scanButton.disabled = true;
        scanButton.textContent = "SCANNING...";

        tempSize.textContent = "Scanning...";
        recycleSize.textContent = "Scanning...";

        try {

            if (!window.pywebview || !window.pywebview.api) {
                throw new Error("Backend not connected");
            }

            const result = await window.pywebview.api.scan_junk();

            console.log("Scan result:", result);

            if (!result || result.error) {
                throw new Error(result?.error || "Invalid scan result");
            }

            tempSize.textContent = result.files_found + " files";
            recycleSize.textContent = result.size_mb + " MB";

        } catch (error) {

            console.error("Scan error:", error);

            tempSize.textContent = "Scan failed";
            recycleSize.textContent = "Scan failed";

        } finally {

            scanButton.disabled = false;
            scanButton.innerHTML = '<span class="scan-icon">⌕</span> SCAN FOR JUNK';

        }

    });


    // ==============================
    // DISK INFORMATION - DRIVE C:
    // ==============================

    async function loadDiskInformation() {

        try {

            const disks = await window.pywebview.api.get_disk_info();

            if (!Array.isArray(disks)) {
                throw new Error("Invalid disk information");
            }

            const disk = disks.find(
                item => item.name.toUpperCase() === "C:\\"
            );

            if (!disk) {
                throw new Error("Drive C: not found");
            }

            freeSpace.textContent = disk.free + " GB";
            totalSpace.textContent = disk.total + " GB";
            usedSpace.textContent = "Used: " + disk.used + " GB";

            diskProgress.style.width = disk.percent + "%";

        } catch (error) {

            console.error("Disk information error:", error);

            freeSpace.textContent = "Unavailable";
            totalSpace.textContent = "Unavailable";
            usedSpace.textContent = "Could not load disk information";

            diskProgress.style.width = "0%";

        }

    }


    // ==============================
    // PYWEBVIEW READY
    // ==============================

    window.addEventListener("pywebviewready", () => {
        loadDiskInformation();
    });

});
