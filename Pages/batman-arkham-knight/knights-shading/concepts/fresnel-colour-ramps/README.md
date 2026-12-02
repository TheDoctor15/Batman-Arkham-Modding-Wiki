---
cover: ../../../../.gitbook/assets/image (8).png
coverY: 0
---

# Fresnel/Colour Ramps

{% hint style="info" %}
**Terminology:**\
F0: where the surface is perpendicular to the camera.\
F90: where the surface normal is 90 degrees from the camera. In other words, at grazing angles relative to the camera view.
{% endhint %}

## What is fresnel?

The effect we call fresnel is the angle between the camera and surface.\
This in result creates a gradient like this:

<figure><img src="../../../../.gitbook/assets/Screenshot 2025-06-24 011247.png" alt=""><figcaption></figcaption></figure>

This gradient is used as UV for the **colour ramp map**.

The colour ramp map essentially just contains a gradient from top to bottom, with the top end usually being the "inner colour" (F0). This is how that will look:

<div align="left"><figure><img src="../../../../.gitbook/assets/Screenshot 2025-06-24 011336.png" alt="" width="563"><figcaption><p>The image on the right is the colour ramp map.</p></figcaption></figure> <figure><img src="../../../../.gitbook/assets/image (70).png" alt="" width="51"><figcaption></figcaption></figure></div>

***

## How is it applied?

Fresnel is applied differently per material. These two methods are the most common ones:

### Multiply add

The colour ramp is multiplied by the diffuse and then added onto the base color. \
Sometimes there is a scalar parameter that also determines the strength of this effect. \
(Called `Fresnel colour multiply by diffuse value` in `Batman_BM3_V2_Metal_and_Rubber_MASTER_MAT` )

### Multiply

The colour ramp is directly multiplied with the base color

***

## Other approaches to the fresnel effect

Utilising fake aniso with a radial anisotropic ramp you can recreate the fresnel effect. Take forexample Batgirl's material. Read more about fake aniso here [fake-aniso.md](../anisotropy/fake-aniso.md "mention").

***

## Examples of fresnel ingame

<figure><img src="../../../../.gitbook/assets/image (8).png" alt=""><figcaption><p>V8 Batman Leathers</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/image (6).png" alt=""><figcaption><p>Anime Batman Logo</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/image (7).png" alt=""><figcaption><p>Anime Batman Cowl</p></figcaption></figure>

