![Pixel art of a metro crossing the Hyderabad skyline at dusk while a rooftop cat watches](./hyderabad.gif)

## Hey, I’m Hari.

I study AI & machine learning and build web apps with React. I like the parts of frontend development that you only notice when they break. Did your progress survive a refresh? Did that button count your click twice?

<img align="right" width="40%" src="./night-shift/desk.gif" alt="Pixel coder typing beside a cat under the Hyderabad moon"/>

### Can you spot the bug?

During my VELOOP internship, I worked on a rewards dashboard that remembers your XP. Here’s a small puzzle inspired by it. You have **6,420 XP** and just earned **30**. What will the counter show?

<br clear="right"/>

```js
localStorage.setItem("xp", "6420")
const xp = localStorage.getItem("xp")
console.log(xp + 30)
```

<details>
<summary><strong>Reveal the output and the fix</strong></summary>

It prints <code>642030</code>. The browser returns the stored XP as a string, so JavaScript joins the two values. Convert the saved value to a number before adding the reward.

```js
const stored = Number(localStorage.getItem("xp") ?? 0)
const xp = Number.isFinite(stored) ? stored : 0
console.log(xp + 30) // 6450
```

One more thing I’d test is what happens when someone clicks **Claim** twice. Correct arithmetic alone won’t stop a duplicate reward.

[Explore VELOOP Rewards](https://veloop-rewards-liart.vercel.app/)

</details>

### What I’m working on

**FutureFlow AI** · I’m building a career recommendation app. I’ve tested registration, password resets and protected routes. One question I’m exploring is how to explain *why* a career matches someone’s interests.

**[CityPulse AI](https://citypulse-ai-mauve.vercel.app/)** · What happens to a street as simulated rainfall increases? I’ve been working on ways to show waterlogging and road hazards together.

<details>
<summary><strong>Open five more projects</strong></summary>

- **[CareConnect](https://care-connect-rose-tau.vercel.app/)** helps people compare nearby hospitals by distance and health concern, with multilingual support.
- **[Find_Out](https://findout-henna.vercel.app/)** was a team project. I worked on the React frontend that communicates with the backend API.
- **[Siera AI](https://sieraaivercel.vercel.app/)** connects a chat interface to an AI model through an API.
- **EliteKart** brings product browsing, reviews and checkout into one shopping flow.
- **[FleetFlow](https://fleetflow-three-xi.vercel.app/)** tracks vehicle rentals, maintenance and payments.

</details>

### Tools I use

![HTML, CSS, JavaScript, React, Python, SQL, Supabase, Firebase, Git, GitHub, Vercel and AI API integration](./night-shift/tools.png)

### GitHub activity

[![Public repositories, followers and a snake moving across my GitHub contribution calendar](./night-shift/activity.svg)](https://github.com/Harish-Pasunuru#year-list-container)

[LinkedIn](https://www.linkedin.com/in/harish-pasunuru-309819380) · [Portfolio](https://portifolio-liard-zeta.vercel.app/) · [Repositories](https://github.com/Harish-Pasunuru?tab=repositories)

![Dawn over the pixel city](./night-shift/dawn.png)
