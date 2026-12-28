# Story, narration and voice

Read this whenever a story is being chosen or written, or a voice is made.

## Ten ideas

Give **10 story ideas** when the person starts this skill without a story, asks for one, or says they are looking for one. If they arrive with their own story, use it and give no list.

Every time you suggest a story, one or ten, give each idea:

1. **Title**, with its origin label beside or directly below it.
2. **Premise:** the main situation, in a sentence or two. The hook can open it.
3. **Angle:** what makes it funny or gripping.
4. **Possible twist:** the unexpected ending, briefly, without giving everything away.

Keep each part short. Pick strong hooks, problems that escalate and endings people remember. Then name your favourite and wait.

Vary the genres and situations: everyday comedy, ridiculous inventions, history, strange true stories, fictional mysteries, work, survival, unusual jobs, unexpected encounters, dark comedy, irony and misunderstandings, unbelievable invented situations. Do not fall back on inventors, burglars, lazy people or whatever was pitched before.

- Every idea must be buildable here: there are four puppets (gus, ivy, leo, max); places are the street or simple sets built in the scene.
- Do not repeat ideas already pitched or made (check memory and earlier turns).
- No stock endings (it was a dream, he was a ghost all along, the robot wants to be human), no moral at the end.
- Rick's Clips is a model for tone and structure. Never reuse their stories or lines.

## Origin labels

- **[TRUE STORY]**: a real, documented event or a real person's experience. Nothing invented is told as fact. Real names only when publicly documented and relevant. Say which scenes or lines are dramatized.
- **[FICTIONAL STORY]**: invented. Characters, places and endings are free. Do not dress it up as history.
- **[INSPIRED BY REAL EVENTS]**: a real event behind it, with invented characters, dialogue or situations. Name the real event.

A true story, and the event behind an inspired one, is checked against two independent sources before it goes into a script. If it cannot be checked, say so and do not label it TRUE STORY. The label stays with the story into the script.

## Names

- A story name is separate from the puppet id: gus, ivy, leo and max are only looks in the code. Never use them as story names just because of the puppet.
- Name a character who matters, comes back, or has relationships or a personality. Someone who appears once can be "the burglar", "the neighbor", "the shopkeeper". Not every story needs a name.
- Pick names that fit the person, setting and background, supporting characters too, from the whole range of real names. Do not reuse names from earlier stories (check memory and earlier turns).
- Once chosen, a name stays the same through script, captions, voice and film.

## Where the humour comes from

It is part of the plot, not jokes laid on top. A relatable person wants something small. Each thing they do about it sounds reasonable in the moment and makes it worse. The ending is caused by their own earlier choice, so plant that choice early and do not explain it. Tell it like a friend telling a ridiculous story: plain words, dry, no winking at the joke.

## Script shape

| Part | What it does | Roughly |
|---|---|---|
| A. Hook | one odd, funny or unexpected statement, no greeting | first 10 % |
| B. Context | starts with "You see," : who this is and why | by 30 % |
| C. Development | what they do and why | to 55 % |
| D. Escalation | two or three steps, each worse | to 85 % |
| E. Punchline | the reveal or irony, then stop | last 15 % |

- "You see," appears once, as sentence 2 or 3. Never as the first words. (Rick's Clips themselves use it later, at the explanation. The maker wants it right after the hook.)
- The hook may say what was done, never why it will backfire.
- After the hook, tell it in the present tense. Start some sentences with So, But, And, Then.
- Narrator in third person, contractions, short everyday words. No "like and follow", no closing question.
- One new picture for each new thought.

## The voice: Garrett on Speko

Voice id `POBHtemksfWQbng0`, vendor `gradium`, American male (catalog labels: calm, deep, smooth). With the Speko tools:

```json
{"text": "...", "voice": "POBHtemksfWQbng0", "intent": {"language": "en"},
 "constraints": {"allowedProviders": {"tts": ["gradium"]}}}
```

- Writing "sounds like Garrett" changes nothing; the voice id does. If the id is refused, search the voices for "Garrett" again. Never switch voices without asking.
- Leave `speed` unset (1.0). Change it only if the maker asks.
- Do not count on `instructions` for acting. Get expression from the writing: a short sentence before the reveal, punctuation, one stressed word. Listen to the take and rewrite a line that falls flat.
- Synthesis costs the maker's Speko credit: make it after the script is approved, and say when you re-make it.
- Without Speko, or if the sound file cannot be downloaded into the workspace, ask the maker to generate or download it and upload the file.

## Less dead air, same speaking speed

After every synthesis, cut the gaps (speech itself is not sped up):

```
python3 "<skill folder>/scripts/voice.py" take.mp3 voice.wav
```

Pauses longer than 0.3 s become 0.22 s and the silence at both ends goes. To keep a comedy beat, give its time in the take: `--keep 31.4` (repeatable). One or two per film, before the punchline or for a visual joke, under 1 s.

Set shot lengths from `voice.wav`, never from the raw take, and put captions on its words.

Rick's Clips talk at 200 to 235 words a minute. At a relaxed 1.0 Garrett may be slower, and the Rick's Clips check will say so. The maker's choice of an unhurried pace wins.

## Acting the jokes

`directing.md` has the reaction timing. On top of it: every sentence gets something visible to do (an action, a face, a camera push), the picture may add a joke the voice does not say, and the face for the punchline lands just after the key word, not before it. The half second before a big face happens under the narration, unless it is one of the kept beats.
