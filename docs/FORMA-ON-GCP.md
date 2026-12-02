# Forma at ai-alchemy.ca/forma/ — effect on this site

Forma, the browser vector studio, is planned to run on Google Cloud Run behind a Google load balancer at `https://ai-alchemy.ca/forma/`. The plan, costs, verification and rollback are in the Forma repository: `docs/deploy/GCP-CLOUD-RUN.md` on branch `claude/zealous-gates-6c141k` (arushanovdavid-web/Forma).

What it means for this site:

- **No files in this repository change.** GitHub Pages keeps building and serving the site from `main`.
- **Current state (2026-12-02).** `ai-alchemy.ca` resolves to GitHub Pages: A records `185.199.108–111.153`, and `www` is a CNAME to `arushanovdavid-web.github.io`. DNS is at GoDaddy. Nothing has been changed.
- **If no Google load balancer already exists.** The plan puts one in front of the apex:
  - `/forma/*` goes to Cloud Run.
  - Every other path goes to GitHub Pages, unchanged.
  - This needs the owner's approval for two DNS changes: an additive certificate CNAME, then the apex A record moving to the load balancer IP.
  - Before DNS moves, the site is tested through the load balancer with `curl --resolve`.
- **Rollback.** Restore the four GitHub Pages A records above. `www` is never touched.
- **Path reserved.** The site must not publish anything under `/forma/`. That path belongs to the studio.
