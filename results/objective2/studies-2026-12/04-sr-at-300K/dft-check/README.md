# DFT check of ORB on 300 K frames (inputs ready, NOT run)
16 single points, same settings as the c3b campaign: hosts m02, m12, m16, m26; frames 660 and 1155 of the 300 K runs; Sr on site 124 (next to the
vacancy) or 76 (far) in the SAME frame. About 6.2 min each, 1.7 node-h; cap 2.5 node-h.
Run: copy `inputs/` and `queue_sr300.sh` to /data/work/s8_sr300/, then `nohup bash queue_sr300.sh &`. One pw.x at a time. Outputs go to `outputs/`.
Read-out: E(Sr124) - E(Sr76) per frame against `orb_prediction.txt` (8 to 262 meV, mean 120.5).
Rule, fixed before any DFT: ORB is confirmed at 300 K if the mean difference is within 25 meV and the RMSE over the 8 frames is at most 40 meV.
Force RMSE is reported too (the benchmark note asked for less than about 60 meV/A).
