import subprocess
import glob

def compress(pattern, out='out.tar.gz'):
    files = glob.glob(pattern)

    if not files:
        return 1

    return subprocess.run(
        ['tar', '-czf', out, '--', *files],
        shell=False
    ).returncode
