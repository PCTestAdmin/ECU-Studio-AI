# ECU Studio AI 1.22 · Development preview

[Deutsch](PREVIEW_1.22.de.md) · [Official downloads](https://github.com/PCTestAdmin/ECU-Studio-AI/releases)

This page previews work on 1.22. The screenshots show dev1 and the measurements compare dev1 and dev2. The stable version remains 1.21.0.

## Roadmap

- Add Russian as a third language for the interface, installer, safety dialogs, guides and screenshots.
- Test GitHub sign-in with an external account and separately verify submission of an approved report.
- Find more exact maps while keeping false detections level or lower. Check X and Y axis assignments separately.
- Evaluate MEVD17, MSV90 and MSD80 identifiers and data layouts separately. Support ratings require suitable reference data.
- Reserve test data before tuning, assess confidence calibration and measure runtime and memory use.

There is no release date yet. See the [full roadmap in German](../ROADMAP.md) for longer-term plans.

## Community Center

The overview lets you report a bug, suggest a feature or give feedback on map detection.
GitHub sign-in is optional. You can prepare a draft locally.

![Dark Community Center with feedback categories and a separate way to report security issues](images/community/en-dark-home.png)

Review the text and data before sharing. The zoom example is fictional.
These screenshots were taken while signed out. No issue was submitted.

![Light report form with an example about zoom settings and the complete preview on the right](images/community/en-light-bug.png)

GitHub issues are public. Leave out names, file paths, credentials, firmware and confidential information.
Use the [private reporting process](../SECURITY.md) for security concerns.

## Synthetic benchmark

Two layout generators produced 96 synthetic images containing 1,357 known two-dimensional maps.
The detectors received bytes only. All methods ran on the same images. v113 remains the default.
The experimental reading search checks alternative boundaries and data types. The deep scan adds candidates
near pairs of axes. Both experiments are off by default.

| Method | Exact | False detections | Precision | Recall | F1 | Mean ms/image |
|---|---:|---:|---:|---:|---:|---:|
| Default with v113 | 340 | 722 | 32.02% | 25.06% | 28.11% | 447 |
| Reading search dev2 | 438 | 481 | 47.66% | 32.28% | 38.49% | 560 |
| Deep scan dev1 | 460 | 566 | 44.83% | 33.90% | 38.61% | 813 |
| Deep scan dev2 | 482 | 486 | 49.79% | 35.52% | 41.46% | 812 |

On the same test images, the dev2 deep scan gained 22 exact matches and produced 80 fewer false detections.
All additional matches came from one of the two generators. 875 maps had no exact match.
Of 303 exact matches with linked axes, 218 had the correct axis pair. On eight separate control images
containing simple counters, each method produced 81 false detections in total.

An exact match requires the same start address, both dimensions in either order and the same cell width.
Each layout counts once at most. A partial overlap can count as a false detection.
Precision is the share of proposals that match exactly. Recall is the share of reference maps found exactly.
F1 is their harmonic mean. Rates use pooled counts.

**Limitations.** The test images were kept separate from training and development images.
Generated structures can still resemble each other across sets. Exact geometry does not establish signedness,
byte order, axes, physical scaling or function. Timings are local measurements with the model loaded.
On six images measured separately, peak allocations tracked by `tracemalloc` reached about 4.03 MiB for each method.
Total process memory is higher. These results cannot predict performance on real ECUs or establish that a map is safe to edit.
