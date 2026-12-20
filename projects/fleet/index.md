---
hero_caption: >
  The fleet, with Misha and Ivan Vasilievich of its crew. All three pictures
  were made with an image model, for Fleet's own dashboard.
period: 2026–present
rows:
  harbor:
    caption: >
      The four stages a new idea passes in the harbor before it becomes a
      repository. The dashboard shows each idea with the picture of its stage,
      made with an image model.
    pictures:
      - {src: /projects/fleet/harbor-brainstorm.jpg, label: "Brainstorm: a sketch"}
      - {src: /projects/fleet/harbor-designed.jpg, label: "Designed: a blueprint"}
      - {src: /projects/fleet/harbor-cleared.jpg, label: "Cleared: the gangway is down"}
      - {src: /projects/fleet/harbor-launched.jpg, label: "Launched: a repository at sea"}
  crew:
    caption: >
      Misha and Ivan Vasilievich, in the portraits they wore in autumn 2026,
      made with an image model.
    pictures:
      - {src: /projects/fleet/crew-misha.jpg, label: "Misha, the harbormaster, keeps the watch"}
      - {src: /projects/fleet/crew-ivan.jpg, label: "Ivan Vasilievich brings new tools to order"}
  hands:
    caption: >
      The shipwright and the aide, in their autumn 2026 portraits, made with an image model.
    pictures:
      - {src: /projects/fleet/crew-shipwright.jpg, label: "The shipwright builds one commissioned job"}
      - {src: /projects/fleet/crew-aide.jpg, label: "The aide looks, judges and reports"}
---

My research lives in well over a hundred git repositories: analysis code,
papers, lectures, lab instruments and CAD. Much of the daily work in them is
now done by AI coding agents. Fleet is how I keep that in hand: one map of
every project, one set of house rules, and a crew.

<!--more-->

## How it works

- **A map.** Every repository has an entry: what it is for, what state it is
  in, and what it is waiting for. A small local dashboard shows the map and
  the decisions that wait for me.
- **The same handoff everywhere.** Each repository keeps notes for the next
  agent, a changelog, its open questions and dated session logs. A new session
  reads them and carries on where the last one stopped, instead of
  rediscovering the project.
- **House rules.** How to commit, test, version and hand over, and what stays
  private. They were distilled from the repositories themselves, and every
  repository follows them.
- **A harbor for new ideas.** An idea is brainstormed, designed and cleared
  before it gets a repository of its own. Then it is launched.

[[harbor]]

## A crew, not a toolbox

The standing roles got names, characters and portraits, and two of them
represent Fleet. Misha is the harbormaster: he watches over the map and the
rules and sends work where it belongs. The watch passes from session to
session, and whichever session takes it is Misha for that shift, numbered like
a ship's watch. Ivan Vasilievich is called in when new agent tools have to be
set up and brought to order; his banner says that unsettled automation
requires a ruler.

[[crew]]

Two more roles come and go with the work. The shipwright is commissioned by
the harbormaster for one bounded build, with its files, a definition of done
and a stopping point. It builds, returns the work with its evidence, and the
harbormaster reads the changes and signs the commit; one commission ends the
role. The aide is summoned by me while a watch is already standing, often on
another computer. It looks into one question, reports in a letter with its
evidence, and changes nothing. One is a builder sent out with a job, the other
a witness called in alongside the watch.

[[hands]]

The crew also has a lab: the room where local services are started and
stopped. Every dashboard or test server an agent needs runs through it, out of
sight, with a log and a clean way to stop it, so nothing is left running
behind.

![A white laboratory on a space station: a glowing ring of plasma in a round vessel, a control desk, physics books and a sleeping cat.](/projects/fleet/lab.jpg "The lab, made with an image model like the portraits.")

Personality matters. An agent with a name and a clear job is easier to brief,
and easier to keep to that job, than an anonymous tool. I have since stopped
making portraits, but the point stands.

Fleet itself stays private; this page gives the idea.
