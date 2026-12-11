---
title: About
---
# About tensor4all

tensor4all is an open research community. We develop tensor network methods, such as tensor cross interpolation, quantics tensor trains and tree tensor networks, and the Rust software stack that runs them. Anyone is welcome to join the [Matrix space](matrix.html) and the [monthly meetings](community.html#meetings).

## Core groups

These groups are committed to developing the Rust stack over the long term.

* Waintal group, CEA Grenoble (Xavier Waintal)
* Shinaoka group, Saitama University (Hiroshi Shinaoka)
* von Delft group, LMU Munich (Jan von Delft)
* Liu group, HKUST (Guangzhou) (Jin-Guo Liu): optimization and quantum computing
* Chen group, HKUST (Guangzhou) (Guo Chen): quantum chemistry

Hiroshi Shinaoka coordinates the community for now. We keep the organization deliberately light.

The Center for Computational Quantum Physics (CCQ) at the Flatiron Institute stays loosely in the loop.

## Active developers

Everyone with a pull request merged into a public tensor4all repository since {{ site.data.developers.since | date: "%B %-d, %Y" }}. The list is updated every month.

<ul>
{% for p in site.data.developers.people %}  <li>{% if p.name != p.login %}{{ p.name }}{% if p.affiliation != "" %}, {{ p.affiliation }}{% endif %} ({% endif %}<a href="https://github.com/{{ p.login }}">@{{ p.login }}</a>{% if p.name != p.login %}){% endif %}</li>
{% endfor %}</ul>

## Past contributions

tensor4all grew out of xfac and TensorCrossInterpolation.jl. The [Contributions](contributions.html) page records that history and the people who built it.
