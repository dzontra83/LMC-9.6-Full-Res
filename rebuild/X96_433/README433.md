# X96_433 - soft lens switch v4

432 (19:43): walk still never reached the back-camera wrapper; GCam kept opening the start lens.
433 stops chasing objects and changes the open itself: soft switch stores the chosen id, the acquire open hook
returns it for rear opens, and Lpee.b (CameraDeviceOpenerImpl#open) now opens the id the hook returns.
Risk: GCam still configures the session with the start lens characteristics.
