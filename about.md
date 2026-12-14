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

## Maintainers

These are the people who currently review and merge pull requests in each Rust repository. Ask them when you want to contribute.

| Repository | Maintainers |
|---|---|
| [tensor4all-rs](https://github.com/tensor4all/tensor4all-rs) | Hiroshi Shinaoka, Satoshi Terasaki, Martin Mikkelsen, Lingrui Cheng |
| [tenferro-rs](https://github.com/tensor4all/tenferro-rs) | Hiroshi Shinaoka, Satoshi Terasaki, Ryo Watanabe, Jin-Guo Liu |
| [tenferro-sci-rs](https://github.com/tensor4all/tenferro-sci-rs) | Hiroshi Shinaoka, Lingrui Cheng |
| [tcontract-rs](https://github.com/tensor4all/tcontract-rs) | Jin-Guo Liu, Ryo Watanabe, Ning-Yuan Chen |
| [tlinalg-rs](https://github.com/tensor4all/tlinalg-rs) | Jin-Guo Liu, Ryo Watanabe |
| [colmat-rs](https://github.com/tensor4all/colmat-rs) | Satoshi Terasaki, Jin-Guo Liu |
| [threadteam-rs](https://github.com/tensor4all/threadteam-rs) | Ryo Watanabe |
| [strided-rs](https://github.com/tensor4all/strided-rs) | Ryo Watanabe |
| [quanticsgrids-rs](https://github.com/tensor4all/quanticsgrids-rs) | Samuel Badr |
| [pencil-rs](https://github.com/tensor4all/pencil-rs) | Kosuke Nogaki |

**Volunteers welcome.** We are looking for more maintainers, especially for tenferro-sci-rs. If you would like to help maintain a repository, say so in the [Matrix space](matrix.html) or contact Hiroshi Shinaoka.

## Recent contributors

Everyone with a pull request merged into a public tensor4all repository since {{ site.data.developers.since | date: "%B %-d, %Y" }}. The list is updated every month.

<ul>
{% for p in site.data.developers.people %}  <li>{% if p.name != p.login %}{{ p.name }}{% if p.affiliation != "" %}, {{ p.affiliation }}{% endif %} ({% endif %}<a href="https://github.com/{{ p.login }}">@{{ p.login }}</a>{% if p.name != p.login %}){% endif %}</li>
{% endfor %}</ul>

## Past contributions

tensor4all grew out of xfac and TensorCrossInterpolation.jl. The [Contributions](contributions.html) page records that history and the people who built it.
