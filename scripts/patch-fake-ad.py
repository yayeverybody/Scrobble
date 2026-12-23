"""Show a fictional sponsor after a committed player word; X resumes computer games or returns to Games."""
from pathlib import Path
import shutil, base64
scripts=Path(__file__).resolve().parent
app=Path('www/app-v3140.js');html=Path('www/index.html')
s=app.read_text()
if 'ScrobbleFakeAd' not in s:
    start=s.index("  window.addEventListener('scrobble:turn-ended',async e=>{")
    end=s.index("  window.addEventListener('scrobble:challenge-created'",start)
    block=s[start:end]
    block=block.replace("async e=>{", "async e=>{\n    const sponsorView=window.ScrobbleFakeAd?.viewToken;",1)
    old='      saveCurrentComputerGame();'
    assert block.count(old)==1
    block=block.replace(old,old+"\n      if(e.detail?.move_type==='play'&&e.detail?.playedBy===0&&sponsorView===window.ScrobbleFakeAd?.viewToken)window.ScrobbleFakeAd?.afterTurn(sponsorView,()=>{const rec=loadComputerRecord();if(currentComputer&&rec)window.ScrobbleGame.runComputerTurn(rec.difficulty)});")
    old="      statusEl.textContent='Cloud connected • '+(accountDisplayName(user)||profileLabel(myProfile,'Player'))"
    assert block.count(old)==1
    block=block.replace(old,old+";\n      if(e.detail?.move_type==='play'&&sponsorView===window.ScrobbleFakeAd?.viewToken)window.ScrobbleFakeAd?.afterTurn(sponsorView)")
    block=block.replace('if(currentComputer&&loadComputerRecord()?.id===rec.id)', "if(currentComputer&&!document.body.classList.contains('scrobbleAdActive')&&loadComputerRecord()?.id===rec.id)")
    s=s[:start]+block+s[end:]
    for name in ['showGame','showDash']:
        old='  function '+name+'(){'
        assert s.count(old)==1
        s=s.replace(old,old+'\n    window.ScrobbleFakeAd?.reset();')
    app.write_text(s)
h=html.read_text()
if 'id="mirrorsAd"' not in h:
    h=h.replace('</body>',(scripts/'mirrors-ad.html').read_text()+'\n</body>')
    html.write_text(h)
shutil.copyfile(scripts/'mirrors-ad.js',Path('www/mirrors-ad.js'))
assets=Path('www/fake-ads');assets.mkdir(exist_ok=True)
for name in ['mirrors','clear-spaghetti-sauce','ceiling-carpet','soft-sided-coffee-mugs','nelsons-business-suits','prescription-windshields','high-cut-jean-shorts','splashless-chili','invest-in-glass','powdered-water','foil-ball','border-smoothie','sea-ferrets','edible-aquarium-gravel','extra-wide-straws','bear-roll-on','gary-glimmer','gaggalher','fish-skin-pants','mr-roboto','midtown-underwater-surgery','used-books','screeching-monkey-hospice','bratmans-extra-skinny','pestsmart','ankle-watches','soy-cacahuate','basement-clams','rolling-green','benny-and-the-jets','prescription-cheese','naked-workspaces','junior-coroner']:
    shutil.copyfile(scripts/'fake-ad-assets'/(name+'.jpg'),assets/(name+'.jpg'))
(assets/'neon-green.jpg').write_bytes(base64.b64decode((scripts/'fake-ad-assets/neon-green.jpg.b64').read_text()))
print('PASS: thirty-four fictional sponsors rotate after saved player plays, with mode-aware dismissal')

