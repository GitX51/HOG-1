# Rebuild only the Mac host (dmhost) after editing nxnative, ~1 min. Run from nxnative/: python -u ../tools/machost.py
# Only while the game is not running. TID env defaults to Hogwarts Legacy.
import os, sys
from pathlib import Path
TID = os.environ.get('TID', '0100F7E00C70E000')
repo = Path.cwd(); B = (repo / f'../input/{TID}_build').resolve()
sys.path.insert(0, str(repo / 'scripts')); sys.path.insert(0, str(repo / 'dm/games'))
import build_ipa_from_nsp as b
import game
os.environ['DM_GAMES_DIR'] = str(B / 'profile'); os.environ['DM_GAMES_FIRST'] = '1'
g = game.load(str(B / f'profile/{TID}'))
env = dict(os.environ)
logs = B / 'logs'; logs.mkdir(exist_ok=True)
print(b.build_mac_host(repo, B / 'tools/dmhost', env, logs, g))
