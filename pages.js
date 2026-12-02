const menu=document.querySelector('#menu');const nav=document.querySelector('#nav');menu.addEventListener('click',()=>{const open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open))});nav.addEventListener('click',event=>{if(event.target.closest('a')){nav.classList.remove('open');menu.setAttribute('aria-expanded','false')}});
const links=document.querySelectorAll('.screenshot-link');if(links.length){const dialog=document.createElement('dialog');dialog.className='image-viewer';const close=document.createElement('button');close.type='button';close.textContent='×';close.setAttribute('aria-label',document.documentElement.lang==='ko'?'닫기':'Close');const stage=document.createElement('div');stage.className='viewer-stage';const image=document.createElement('img');stage.append(image);const caption=document.createElement('p');dialog.append(close,stage,caption);document.body.append(dialog);close.addEventListener('click',()=>dialog.close());dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});links.forEach(link=>link.addEventListener('click',event=>{event.preventDefault();image.src=link.href;image.alt=link.querySelector('img').alt;stage.querySelector('svg')?.remove();const mark=link.querySelector('svg');if(mark)stage.append(mark.cloneNode(true));caption.textContent=image.alt;dialog.showModal()}))}

const scoutNav = document.querySelector(".scout-nav");
const mobTabs = document.querySelector(".scout-mob-tabs");
if (scoutNav) {
  const featureLinks = [...scoutNav.querySelectorAll('a[href^="#feature-"]')];
  const reports = [...document.querySelectorAll(".scout-reports .feature-story")];
  const mobChips = mobTabs ? [...mobTabs.querySelectorAll(".scout-mob-chip")] : [];
  const defaultId = featureLinks[0]?.hash || "#feature-1";
  let activeMobGroup = mobChips[0]?.dataset.group || "scouting";

  function applyMobileGroup(groupKey) {
    activeMobGroup = groupKey;
    for (const chip of mobChips) {
      chip.setAttribute("aria-pressed", String(chip.dataset.group === groupKey));
    }
    for (const report of reports) {
      report.dataset.mobHidden = String(report.dataset.group !== groupKey);
    }
  }

  function selectReport(hash) {
    const selected = featureLinks.some(link => link.hash === hash) ? hash : defaultId;
    for (const report of reports) {
      report.hidden = "#" + report.id !== selected;
    }
    for (const link of featureLinks) {
      if (link.hash === selected) {
        link.setAttribute("aria-current", "true");
        if (link.dataset.group) applyMobileGroup(link.dataset.group);
      } else {
        link.removeAttribute("aria-current");
      }
    }
  }

  scoutNav.addEventListener("click", event => {
    const link = event.target.closest('a[href^="#feature-"]');
    if (link) {
      event.preventDefault();
      history.replaceState(null, "", link.hash);
      selectReport(link.hash);
    }
  });

  if (mobTabs) {
    mobTabs.addEventListener("click", event => {
      const chip = event.target.closest(".scout-mob-chip");
      if (chip) {
        applyMobileGroup(chip.dataset.group);
      }
    });
  }

  window.addEventListener("hashchange", () => selectReport(location.hash));
  applyMobileGroup(activeMobGroup);
  selectReport(location.hash);
}
