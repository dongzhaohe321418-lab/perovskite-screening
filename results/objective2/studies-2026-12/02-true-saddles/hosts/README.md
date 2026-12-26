# Dopant-free hops at true saddles (ORB v3 conservative-inf mpa)

`<hop>_ini / _ts / _fin.extxyz`: start (vacancy at j), saddle, end (vacancy at i). `hosts.json`: energies, curvatures, mobile atoms. `<hop>_hop_mode.npy`: unstable mode, x y z of the mobile atoms in the order of `mobile_index232`.

- Potential: `orb-v3-conservative-inf-mpa-20250404.ckpt` (sha256 bd1840d1...), orb-models 0.5.5, torch 2.8.0, float32-high, fixed cell.
- Force limit 0.002 eV/A on every mobile atom, for minima and saddles. Second derivatives: forward force differences, 0.01 A.
- Saddle search (`saddle.py`): start at the archived climbing image; the energy is maximised along the unstable mode of the hopping iodide and minimised by BFGS perpendicular to it. Mode check: block Davidson from force differences, exactly one negative curvature required.
- Mobile atoms: archived set plus the first-shell iodides of the two outer Pb.
- **End points are the archived end points, relaxed again. They were NOT reached by going down from the saddle.** They are the lowest known minima. In m00p0 one FA has turned by about 80 degrees between end point and saddle, so the barrier is the saddle energy above the lowest minima and assumes that the FA can turn between hops.
- Connected end points (going down from the saddle on both sides): `<hop>_conn_ini|fin.extxyz`, `conn_<hop>.json`. m01p0 and m02p0 return to the archived end points. m00p0: start 30 meV lower and end 23 meV higher than archived (FA turned); m02p1: start 24 meV higher. Connected KRA 245, 221, 289, 313 meV.
- Needs environment variables ARCH (unpacked neb_orb_bands, pilot archive), NEBCOMMON (folder of nebcommon.py) and MODEL.
