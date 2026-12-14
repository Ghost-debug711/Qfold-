# QFold

A private social publishing workspace, creator demo and collection of original launch films for SG LABZ. The server starts in dry-run mode. Live publishing has not been verified. No account credentials or production data are included.

![Creator homepage](showcase/QFold-Homepage.jpg)

## Start here

- [Dashboard setup, provider documentation and deployment](desk/README.md)
- [Homepage and sample workflow](desk/HOMEPAGE.md)
- [27-second mobile screen recording](showcase/QFold-Workflow-27s.mp4)
- [Mobile homepage](showcase/QFold-Homepage-Phone.jpg) and [TikTok handoff](showcase/QFold-Handoff-Phone.jpg)

For a local sample on a trusted network with Python 3.12 installed, run the following from the repository root.

```sh
cd desk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python preview.py --serve
```

Open http://127.0.0.1:3000/ on that machine. The preview listens on all interfaces. It uses only examples. Run `preview.py` without arguments to build the portable HTML pages. For the private owner app, follow the separate dashboard setup above. The two MP4 files at the root are used by the sample gallery.

## Creative projects

| Folder | Contents |
| --- | --- |
| [crew](crew/README.md) | Latest 30- and 60-second product ads with notification companions and mobile encodes |
| [extended](extended/README.md) | Creator Day film and original Off at Six remix |
| [q3](q3/README.md) | Off at Six and interactive creator demo |
| [q2](q2/README.md) | One Drop and interactive product study |
| [foldfilm](foldfilm/README.md) | After Hours in widescreen, vertical and short cuts |
| [film](film/README.md) | SG LABZ studio teaser, The Work Behind the Frame, and social captions |
| [showcase](showcase/) | Product screenshots, recorded walkthroughs, design study and previous homepage concepts |

Each project has its own build notes. To regenerate the sample recipe, run `python music.py` inside crew before running `bash build_recipe.sh` inside desk. The recipe and the original music are already embedded in the rendered sample video. Artwork, synthetic content and simulated account activity are for demonstrations.

## History and privacy

Early commits labeled “Import snapshot” preserve development versions from the project archives. Import dates record when the archives were committed. The current app is in desk. Older names in the history and showcase are design iterations. This repository is public. The owner dashboard, deployment settings and live media must remain private. Never commit owner uploads, environment secrets, databases, account tokens or live logs. Intermediate renders, local state, build caches and duplicate packaging archives are excluded.
