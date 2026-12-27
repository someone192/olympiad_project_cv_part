# Camera detection experiment

I wanted to know whether a camera could eventually help my [CoreXY loader](https://github.com/someone192/CoreXY-truck-loader) locate objects. I tried training a YOLO detector on a test target.

The physical loader uses predefined pickup positions. This experiment ran separately. Detecting the test target leaves two open questions. How reliably can the detector locate actual boxes, and how accurately can image coordinates be mapped to the gantry?

A useful test would compare predicted and measured pickup positions in millimeters across the work area. I have no end-to-end accuracy result to report.
