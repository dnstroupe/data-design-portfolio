# David Stroupe · Data visualization and UX

I design and build dashboards for government teams and senior leaders, and I'm bringing UX research into how I design them. This repository is my portfolio site.

[Visit the portfolio](https://dnstroupe.github.io/data-design-portfolio/) · [Read the After the Search case study](https://dnstroupe.github.io/data-design-portfolio/after-the-search.html) · [Email me](mailto:d.n.stroupe@gmail.com) · [LinkedIn](https://www.linkedin.com/in/david-stroupe/)

## What is inside

| Page | What it covers |
| --- | --- |
| `index.html` | The lead case study, professional work, Stillroom, open-source data work, and earlier reporting tools |
| `after-the-search.html` | Case study: a PostgreSQL audit of knowledge-base self-service ([dashboard](https://dnstroupe.github.io/kb-journey-audit/dashboard/), [repository](https://github.com/dnstroupe/kb-journey-audit)) |
| `operations.html` | Operational dashboards in Palantir Foundry Workshop (current role) |
| `reporting.html`, `automation.html`, `portal.html` | Earlier Power BI, Power Automate, and SharePoint work |
| `about.html` | Background, experience, education, and training |
| `accessibility.html` | Public accessibility statement |
| `404.html` | Page-not-found page for GitHub Pages |
| `david-stroupe-resume.pdf` | Web copy of my résumé |

The professional summaries describe my work in general terms. Their illustrations are redrawn with fictional content. There are no customer screenshots, operational datasets, or government application files here.

## Run it locally

The site is plain HTML and CSS with self-hosted fonts. There is no JavaScript and nothing to install.

```sh
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Change the content

`build_portfolio.py` writes every HTML page and `style.css`. Make lasting changes there, not in the generated files, then run:

```sh
python3 build_portfolio.py
python3 check_site.py
```

`check_site.py` checks links, anchors, images, page structure, heading order, link-preview tags, color contrast pairs, and guards against publishing a phone number, clearance details, or third-party character names. GitHub Actions runs it on every push.

## Design

See [DESIGN.md](DESIGN.md) for the direction and why. Fonts are Newsreader, Public Sans, and IBM Plex Mono, self-hosted under the SIL Open Font License ([fonts/LICENSES.txt](fonts/LICENSES.txt)).

## Publishing

GitHub Pages serves the root of the `main` branch. There is no database, form, analytics, or API key.

This site has not had a formal Section 508 conformance review. [ACCESSIBILITY.md](ACCESSIBILITY.md) lists the checks and what remains.
