# Validation of the merged file (run 46885921300)
`python -I model/tools/validate_outputs.py` on `outputs.json` (read by run 46890175463): **PASS, 0 errors, 12 warnings** (V10: OP6 manifest declares series but cells have none; M1, M3, M4 manifest notes as in run 3; M4 lists also OP8 to OP13). Rules V1 to V9, V11 ok. sha256 `be094ae4910d3214f0e09c5a7555171f7c634ee40c92858468d45a56b0443604`, 385,378 bytes.
The run itself records two failed points (I1) that the validator does not see because the file holds only the three surviving points.
