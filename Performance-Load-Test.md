# Performance and load test

The 2026-10-11 [review remediation](Review-Remediation) implements web scaling, protected static offload and load-tolerant probes. The final isolated run reached 1,000 users and held for ten minutes, but failed the performance target (63.07% page failures, p95 60.01 s); both replicas stayed ready with zero restarts. Production was not upgraded. The measurements below describe the earlier single-replica deployment.

**Run:** 2026-10-10 18:59–19:01 JST against production (`operations` namespace, MicroK8s) running **v1.113.24**, Helm revision 173, image `ghcr.io/awijesundara/serviceops-server@sha256:d51d83a2d6f5…`.

**Result in one line:** with the current production footprint (one web pod, 1 CPU, 8 request slots) ServiceOps saturated at about **450 concurrent users during sign-in**, well short of the 1,000-user target. The test was stopped after 1.6 minutes because production stopped serving requests.

## What was measured

| | |
|---|---|
| Target | 1,000 concurrent users, 3-minute ramp, 6-minute hold |
| Reached | 452 concurrent users at 1.6 minutes, then stopped to restore service |
| Requests | 814 HTTP requests, 31% failed (refused connections once the web pod went unready) |
| Throughput peak | 14 requests/s |
| Response time (successful requests) | median 17.6 s, p95 38.1 s |
| Real Chromium page loads | 8 page views, median full load 1.35 s, median Largest Contentful Paint 1.24 s (taken in the first minute, before saturation) |
| Web pod | CPU pinned at its 1,000 m limit from minute 0.5; memory peaked at 530 MiB of 1 GiB |
| PostgreSQL | peak 130 m CPU, 179 MiB: not the bottleneck |
| Production impact | readiness failed from about 19:00:10, so the single web pod left the Service; liveness restarted it once at 19:01:38; ready again 19:01:49. Real users could not reach ServiceOps for roughly 1.5–2 minutes. |

![Concurrent users and throughput](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/load-profile.png)

![Server response time](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/response-time.png)

![Error rate](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/errors.png)

![Production pod resources](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/pod-resources.png)

![Response time by action](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/by-action.png)

![Real-browser page loads](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/browser-pages.png)

![Real-browser Largest Contentful Paint](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/browser-lcp.png)

Every recorded request belongs to the sign-in phase (login page, login submit, first dashboard, first-visit static files). Users never reached steady browsing, so this run says nothing yet about steady-state page times under load.

| Action | Requests | Median | p95 |
|---|---:|---:|---:|
| Static files on first visit (CSS, JS, images) | 248 | 29.7 s | 37.3 s |
| `GET /login` | 139 | 9.5 s | 33.2 s |
| `POST /login` | 114 | 22.0 s | 38.1 s |
| `GET /` dashboard after sign-in | 60 | 33.4 s | 40.4 s |

## Why it saturated

1. **Eight request slots on one CPU.** Gunicorn runs 2 workers × 4 threads (`gthread`). Every request, including health checks and static files, competes for those slots.
2. **Sign-in is deliberately expensive.** Each login verifies an Argon2id hash (t=3, 64 MiB, parallelism 4): about 25 ms of wall time and roughly 100 ms of CPU per sign-in. Hundreds of simultaneous sign-ins fill the single CPU.
3. **Static files go through the application.** A first visit loads about 22 files from `/static`. They carry a one-year immutable cache header, so browsers fetch them once, but the whole site sits behind Cloudflare Access, so the edge does not absorb them for new sessions.
4. **Probes share the request queue.** `/live` and `/ready` wait behind user requests. With a 3-second timeout, a busy pod looks dead: readiness removes the only replica (full outage) and liveness restarts it, which drops work in progress.

## Recommendations

| # | Change | Expected effect | Decision needed |
|---|---|---|---|
| 1 | Run at least 2–3 web replicas with 1–2 CPU each, and raise `GUNICORN_WORKERS` to match CPU | Capacity grows roughly with CPU; one busy pod no longer means an outage | Yes: departs from the lean single-replica footprint |
| 2 | Make liveness tolerant of load (for example 10 s timeout, 6 failures) and readiness slower to evict (5 s timeout) | A saturated pod slows down instead of restarting and dropping work | No (chart change) |
| 3 | Serve `/static` from a static file server or Cloudflare cache rule, not Gunicorn | Frees request slots for application pages on first visits | Yes: a cache rule for `/static/*` must bypass Access for public assets only |
| 4 | Consider OWASP's minimum Argon2id cost (t=2, 19 MiB, p=1) | About 45% less hashing time and a quarter of the memory per sign-in | Yes: a security trade-off |
| 5 | Re-run this test after 1–3, with a 10-minute hold | Steady-state page times under load, which this run could not reach | — |

## How the test was run

- **Hybrid load.** 1,000 virtual users in [k6](https://k6.io) 0.56 replay what a browser sends: the login form with its CSRF token, each page's HTML, first-visit static files, background notification polling, and form posts that create incidents and add work notes, with 3–8 seconds of think time. 1,000 real browsers would need about 50–100 GB of memory, so alongside them 30 real headless Chromium sessions (Playwright 1.49.1) recorded true page-load and paint times. The Chromium pod started late (image download), so only 8 browser page views were captured before the stop.
- **Inside the cluster.** Load came from pods on `homeserver-02` straight to the ServiceOps Service, bypassing Cloudflare. Each virtual user presented its own documentation-range client address (RFC 5737), as a real audience would.
- **Isolated data.** All synthetic users (1,030) and tickets lived in a separate `loadtest` tenant that real users cannot see. After the run the tenant and every synthetic account were deactivated, and the temporary NetworkPolicy, Jobs, Secret and ConfigMap were deleted.
- **Measurements.** k6 per-request samples, Chromium Navigation Timing and Largest Contentful Paint, and web/worker/PostgreSQL CPU and memory from each container's cgroup counters every 10 seconds.
- **Reproduce.** [`provision.py`](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/scripts/provision.py) creates the isolated tenant and users, [`browser_flows.js`](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/scripts/browser_flows.js) is the k6 script, [`real_browsers.py`](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/scripts/real_browsers.py) drives Chromium, and [`analyze.py`](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/scripts/analyze.py) draws these graphs. The raw summary is [`summary.json`](https://raw.githubusercontent.com/wiki/awijesundara/ServiceOps/docs/performance/2026-10-10/summary.json). The test password comes from the `LOADTEST_PASSWORD` environment variable; none is stored here.

Running this test against production takes production down at the current size; repeat it against a scaled deployment or an isolated copy.
