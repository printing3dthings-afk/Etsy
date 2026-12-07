#!/bin/bash
# Runs the whole queue; frames already rendered (and valid) are reused. End marker: "BATCH EXIT <code> <date>" in batch.log.
cd /workspace/obc-video-pipeline
python3 obc_video.py batch queue.yaml >> batch.log 2>&1
echo "BATCH EXIT $? $(date)" >> batch.log
