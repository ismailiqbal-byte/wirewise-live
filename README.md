# WireWise Scan
A phone web app (student prototype) that names devices seen by the camera or in photos, places them in a simple 3D room box and predicts possible cable routes.

- **Detection:** YOLOv8n pretrained on Open Images V7 (Ultralytics, AGPL-3.0), run in the browser with ONNX Runtime Web. Create the model files with `make_model.py`.
- **Placement:** phone orientation plus room size, assuming the user stands at the room centre.
- **Routing:** fixed rules from an assumed consumer unit, along ceiling level.

**Limits:** not a measured 3D scan; cannot see hidden wiring; cable and breaker values are typical assumptions. A licensed electrician must verify everything.
