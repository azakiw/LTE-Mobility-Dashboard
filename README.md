# LTE Mobility Dashboard — GitHub Pages

This is a lightweight GitHub Pages loader for the optimized dashboard. The full application is gzip-compressed in `dashboard-page.gz.b64` and decompressed by a modern browser.

## Publish
1. Put `index.html` and `dashboard-page.gz.b64` in the repository root.
2. On GitHub, open **Settings → Pages**.
3. Select **Deploy from a branch**, branch `main`, folder `/(root)`, then Save.
4. Wait for the Pages deployment to complete.

## Use
- Open the published Pages URL.
- Upload the LTE trace workbook in the top upload control.
- Open **Mobility & RF** and upload `Location SITE.csv` (columns: `SITE_ID`, `SITE_NAME`, `SITE_ID_NAME`, `LONGITUDE`, `LATITUDE`).
- The dashboard recalculates the record KPIs/charts from the uploaded trace and draws the site sequence using exact SITE_ID matches. The line indicates chronological serving-site observations, not GPS UE tracking.

## Notes
- The RCA analytical findings from the reviewed trace remain included in the dashboard.
- To reduce repository size and avoid publishing sensitive trace/site data, raw trace rows and site coordinates are not embedded; upload them locally in the browser when needed.
- Uploaded files are processed in-browser only and are not saved or shared to a server.
- CDN access is required for Tailwind, Chart.js, SheetJS and Leaflet; OpenStreetMap tiles require internet access.
