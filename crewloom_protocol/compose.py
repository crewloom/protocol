"""Composition and routing for format 2 protocols.

Both are deterministic string logic. Routing here is keyword matching, a
floor a smarter router can sit on top of; it is not meant to understand intent.
"""


def validate_composition(protocols, known_skills=None, known_tools=None, known_plugins=None):
    """Check a set of protocols that include each other.

    `protocols` maps name -> Protocol. Returns a list of problems: an included
    protocol that is not in the set, an include cycle, and (when the caller
    passes the sets of known names) skills, tools or plugins nobody provides.
    """
    problems = []
    known = {"skills": known_skills, "tools": known_tools, "plugins": known_plugins}
    for name, p in protocols.items():
        for child in p.includes.get("protocols", ()):
            if child not in protocols:
                problems.append(f"{name}: includes unknown protocol {child!r}")
        for kind, avail in known.items():
            if avail is None:
                continue
            for n in p.includes.get(kind, ()):
                if n not in avail:
                    problems.append(f"{name}: includes unknown {kind[:-1]} {n!r}")

    state = {}

    def visit(n, path):
        if state.get(n) == "done" or n not in protocols:
            return
        if state.get(n) == "active":
            problems.append("include cycle: " + " -> ".join(path[path.index(n):] + [n]))
            return
        state[n] = "active"
        for c in protocols[n].includes.get("protocols", ()):
            visit(c, path + [n])
        state[n] = "done"

    for n in protocols:
        visit(n, [])
    return problems


def route(request, protocols):
    """Return candidate protocol names for a request, best first.

    A format 2 protocol with a `routing` block is a candidate when at least one
    `match` phrase appears in the request (case-insensitive substring) and no
    `exclude` phrase does. Order: higher `priority`, then more matched phrases,
    then name.
    """
    text = request.lower()
    scored = []
    for name, p in protocols.items():
        r = p.routing
        if not r or not r.get("match"):
            continue
        if any(x.lower() in text for x in r.get("exclude", ())):
            continue
        hits = sum(1 for m in r["match"] if m.lower() in text)
        if hits:
            scored.append((-r.get("priority", 0), -hits, name))
    return [n for _, _, n in sorted(scored)]


def select_protocol(request, protocols):
    """Pick one protocol, or None when there is no candidate or the top is a tie.

    Returns (name_or_None, candidates). A tie on priority and matches is not
    resolved here; the caller should ask the user.
    """
    cands = route(request, protocols)
    if not cands:
        return None, cands
    if len(cands) > 1:
        a, b = protocols[cands[0]], protocols[cands[1]]
        key = lambda p, n: (
            p.routing.get("priority", 0),
            sum(1 for m in p.routing["match"] if m.lower() in request.lower()),
        )
        if key(a, cands[0]) == key(b, cands[1]):
            return None, cands
    return cands[0], cands
