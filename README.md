<div align="center">

<img src="assets/hero.svg" width="100%" alt="Michael Josewin A: software, AI agents and secure systems"/>

**Open to software, full-stack and AI internships · Chennai / remote**<br/>
B.E. CSE '29 at Sathyabama (CGPA 9.12) · 4 internships · international hackathon winner

[Selected work](#selected-work) · [How it works](#how-it-works) · [Experience](#experience) · [Stack](#stack) · [Wins](#wins) · [Contact](#contact)

<img src="assets/stats.svg" width="100%" alt="CGPA 9.12, 4 internships, 1st at an international hackathon, 1,600+ automated tests"/>

</div>

## About

I build software that is **intelligent, reliable and secure**: AI agents that can change code but never without permission, a private assistant that lives in a 3D room, and edge hardware that keeps working when the internet doesn't. Python and TypeScript by default, C++ when it has to run on a chip. I'm also exploring cybersecurity, because I want to know how systems break before I ship them.

The code behind most of my main projects lives in **private repositories**. This page shows what they do and roughly how they work; walkthroughs and demos are available on request.

<img src="assets/divider.svg" width="100%" alt=""/>

## Selected work

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/card-genos-agent.svg" width="100%" alt="Genos agent diagram"/>

**Genos Agent** <sup>private</sup><br/>
A self-updating AI agent. A team of agents plans, builds and reviews a change, even to Genos itself, inside a sealed sandbox. The change only lands after the owner approves that exact change.

<sub>**1,600+ automated tests** · locked-down containers · owner verification · restart recovery</sub>

`Python` `Docker` `FastAPI` `React` `TypeScript` `Playwright`
</td>
<td width="50%" valign="top">
<img src="assets/card-voca.svg" width="100%" alt="Voca: phone, Bluetooth and voice AI on a laptop"/>

**Voca** <sup>private</sup><br/>
An AI receptionist that answers phone calls. The laptop acts as the phone's Bluetooth headset, which gets around Android's call-audio limits. It talks to the caller, then saves a checked summary and the recording.

<sub>**answers real calls** · no rented number · tells callers it is an AI</sub>

`Kotlin` `Python` `FastAPI` `Pipecat` `PostgreSQL`
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/card-sentinel.svg" width="100%" alt="Sentinel AI: a shield checking what an AI reads"/>

**Sentinel AI** <sup><a href="https://github.com/michaeljosewin2007-lgtm/sentinel-ai">public repo</a></sup><br/>
A firewall against LLM prompt injection. It tracks where every text came from, denies agent tools by default and checks answers before they leave, so risky actions need a person even when an attack goes undetected.

<sub>**408 automated tests** · trust labels · approvals · published detection limits</sub>

`Python` `FastAPI` `PostgreSQL` `React` `Docker`
</td>
<td width="50%" valign="top">
<img src="assets/card-monitor.svg" width="100%" alt="Monitor The Situation: a globe and ranked vulnerabilities"/>

**Monitor The Situation** <sup>private</sup><br/>
A cyber threat intelligence dashboard. It collects public sources, links related reports, ranks vulnerabilities with a score that explains itself and answers questions with cited sources.

<sub>**36 live sources, 40,000+ vulnerabilities** · RAG assistant · runs on one computer</sub>

`Python` `FastAPI` `PostgreSQL` `Redis` `React`
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/card-genos-room.svg" width="100%" alt="Genos assistant 3D room"/>

**Genos Assistant** <sup>private</sup><br/>
A private, local-first AI assistant with a Three.js 3D command center. A character walks to wall screens showing your mail, calendar, tasks and news, and speaks the answers.

<sub>**runs on a local LLM** · read-only account access · approval queue · audit log</sub>

`Three.js` `React Three Fiber` `three-vrm` `FastAPI` `Ollama` `SQLite`
</td>
<td width="50%" valign="top">
<img src="assets/card-lora.svg" width="100%" alt="LoRa vehicle hazard system"/>

**LoRa Vehicle Hazard System** <sup>private</sup><br/>
Vehicles warn each other about hazards over long-range radio, with no internet. A camera pipeline spots risk ahead and a small solar-assisted tag broadcasts the warning.

<sub>**0 packets lost on the hardware bench test** · patent write-up · startup deck</sub>

`ESP32` `LoRa` `C++` `Python` `YOLOv8` `OpenCV`
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/card-voidbound.svg" width="100%" alt="VOIDBOUND: a ship flying past stops to a boss"/>

**VOIDBOUND** <sup>private</sup><br/>
A co-op survival game for 1 to 5 players on Roblox. Fly an armoured ship through six regions, choose where to land, search for loot and fight the final boss.

<sub>**server-authoritative** · delay-compensated combat · locked player saves</sub>

`Luau` `Roblox` `Rojo` `Blender`
</td>
<td width="50%" valign="top">
<img src="assets/card-luxora.svg" width="100%" alt="LUXORA: four hotels with a moving camera"/>

**LUXORA** <sup>private</sup><br/>
Four fictional luxury hotels you can walk through in the browser: scroll-driven tours, first-person exploration with real collision, and a demo booking flow.

<sub>**143 FPS median at 1080p** on an RTX 3050 laptop · scripted Blender pipeline · baked lighting</sub>

`Three.js` `React Three Fiber` `TypeScript` `GSAP` `Blender` `PostgreSQL`
</td>
</tr>
</table>

**Also built:** Agreement Lens, which explains contracts in plain language · Bug Finder, a team of agents that tests websites · my [portfolio](https://michael-josewin.netlify.app) with a talking 3D VTuber guide that only answers questions about my work · a GitHub repository visualiser that turns a codebase into a navigable tree · HopeBridge, an NGO website for InAmigos Foundation.

<img src="assets/divider.svg" width="100%" alt=""/>

## How it works

The ideas, not the implementation.

<details open>
<summary><b>Genos Agent: how a change ships</b></summary>
<br/>
<img src="assets/flow-genos-agent.svg" width="100%" alt="Ask, plan, build, prove, approve, apply"/>
</details>

<details>
<summary><b>Hazard system: from camera to driver</b></summary>
<br/>
<img src="assets/flow-lora.svg" width="100%" alt="See, track, judge, broadcast, warn"/>
</details>

<img src="assets/divider.svg" width="100%" alt=""/>

## Experience

<img src="assets/experience.svg" width="100%" alt="Internships timeline"/>

<details>
<summary>The list, in text</summary>

- **XR | AR | VR | Metaverse Developer Intern**, InGage Technologies · Jun – Jul 2026 · Chennai, hybrid
- **Full Stack Development Intern**, Cognifyz IT Solutions · Dec 2026 – Jan 2027 · remote
- **Full Stack Intern**, InAmigos Foundation · Dec 2026 – Jan 2027 · remote
- **Data Analytics Intern**, SoftServe Hub · Aug – Sep 2025 · Best Performer
</details>

<img src="assets/divider.svg" width="100%" alt=""/>

## Stack

<img src="assets/stack.svg" width="100%" alt="Languages, web, 3D, AI, data, security and embedded tools"/>

<img src="assets/divider.svg" width="100%" alt=""/>

## Wins

<img src="assets/wins.svg" width="100%" alt="Hackathon wins and recognition"/>

<details>
<summary>The list, in text</summary>

- **1st place, Best 3D Classroom Model**: Masters of the Digital Spaces Hackathon 2026, an international hackathon with LUT University, Finland (Team HelioBench)
- **India Book of Records** (31 Oct 2026): part of the record for the most students building GenAI apps at once, 1,200+ participants
- **NPTEL Programming in Java**, IIT Kharagpur: Elite + Gold, 91%
- **1st place, AI-Escape Room**: Dept. of IT, Sathyabama
- **Outstanding Achievement**: AWS Student Builder Group cloud workshop
- **Outstanding Performance**: Sathyabama Startup Cell programme, Team Rising Rockers
- **Lead tutor**: Maths Club "Turn in Time", taught 80+ students
</details>

<img src="assets/divider.svg" width="100%" alt=""/>

## Contact

<div align="center">

<img src="assets/footer.svg" width="100%" alt="Let's build"/>

[Email](mailto:michaeljosewin2007@gmail.com) · [LinkedIn](https://www.linkedin.com/in/michael-josewin-5453543a1/) · [Portfolio](https://michael-josewin.netlify.app)

</div>
