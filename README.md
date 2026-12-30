# WireWise Scan
A phone web app (student prototype) that names devices seen by the camera or in photos, places them in a simple 3D room box and predicts possible cable routes.

- **Live detection:** pretrained COCO-SSD (TensorFlow.js) for common appliances such as TVs, laptops and refrigerators.
- **Deep scan:** pretrained OWL-ViT (Transformers.js) for sockets, switches, taps, lights, fans, air conditioners and routers. Much slower.
- **Placement:** phone orientation plus room size, assuming the user stands at the room centre.
- **Routing:** fixed rules from an assumed consumer unit, along ceiling level.

**Limits:** not a measured 3D scan; cannot see hidden wiring; cable and breaker values are typical assumptions. A licensed electrician must verify everything.
