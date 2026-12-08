import os, glob
cands = [os.environ.get("MSMPI_BIN", ""), r"C:\Program Files\Microsoft MPI\Bin"]
found = [c for c in cands if c and os.path.isfile(os.path.join(c, "mpiexec.exe"))]
if found:
    b = found[0].rstrip("\\") + "\\"
    os.environ["MSMPI_BIN"] = b
    if b.rstrip("\\").lower() not in os.environ["PATH"].lower():
        os.environ["PATH"] = b + ";" + os.environ["PATH"]
for k in ("MSMPI_INC", "MSMPI_LIB64"):
    pass
print("MS-MPI:", found)
