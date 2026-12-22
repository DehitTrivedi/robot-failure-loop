# robot-failure-loop

Finds where robot policies fail, explains why with evidence, and uses those
moments to improve the next model.

## Status

Stage 1 in progress. Nothing here is finished yet.

- [ ] Stage 1: Data engine. Read robot recordings, check quality, version datasets.
- [ ] Stage 2: Failure agent. Find the likely cause of a failure and cite evidence.
- [ ] Stage 3: Model on Jetson. Retrain, compress, deploy, and measure the change.

## Data

Uses public robot datasets only, starting with PushT (`lerobot/pusht`).
