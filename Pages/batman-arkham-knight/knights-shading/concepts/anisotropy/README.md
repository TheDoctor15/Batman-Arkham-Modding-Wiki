---
description: Intermediate
cover: ../../../../.gitbook/assets/image (73).png
coverY: 0
---

# Anisotropy

## What is anisotropy?

Anisotropic highlights are specular highlights. Anisotropic surfaces produce asymmetrical specular highlights, which shift depending on the relation between view angle and light direction in a manner that corresponds with the direction of the surface geometry, whereas isometric surfaces create symmetrical highlights that behave roughly identical from all angles.

Objects that have an isotropic surface, so produce symmetrical highlights, are for example perfect surfaces:\
![](<../../../../.gitbook/assets/image (72).png>)

Objects that have an anisotropic surface, so produce anisotropic highlights, are for example brushed metal or satin fabrics:\
![](<../../../../.gitbook/assets/image (73).png>)          ![](<../../../../.gitbook/assets/image (75).png>)

***

## Why two subpages?

There are two ways to get this effect, the subpages will go over each solution to anisotropy.

Anisotropic Lighting, _specular_ based and physically more accurate.\
[anisotropic-lighting.md](anisotropic-lighting.md "mention")

Fake Aniso, _base color_ based and physically not accurate.\
[fake-aniso.md](fake-aniso.md "mention")

<table><thead><tr><th width="179"></th><th width="262">Good highlight</th><th>broadly supported by many mats</th></tr></thead><tbody><tr><td>Fake Aniso</td><td>❌</td><td>✅</td></tr><tr><td>Anisotropic Lighting</td><td>✅</td><td>❌</td></tr></tbody></table>

Use whichever is more convenient for your usecase.
