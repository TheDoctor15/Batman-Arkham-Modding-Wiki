---
icon: lightbulb-on
---

# Lighting

To start this page off one should read everything discussed on the page linked below, because a good percentage of how lights work are explained there. And it will be redundant to explain the same thing twice.

{% embed url="https://docs.unrealengine.com/udk/Three/LightingReference.html" %}

Using the UDK 2012 July build you can play around with how lights work and directly 1 to 1 copy the properties to Batman: Arkham Knight as they are the same asset. This is ofcourse not necessary but very nice to quickly test or not fully understand some things yet that the docs dont discuss.

[Download UDK\_2012\_07](https://archive.org/download/udkinstaller/UDKInstall-2012-07-BETA2.exe)

***

## Gels

You can see gels as a modifier of how a light looks using a texture. Its usable for texture based shadows, hotspots or whatever depending on the texture you apply to it. This is comparable to light functions but instead of using a material using a texture.

<div><figure><img src="../../.gitbook/assets/Screenshot 2025-10-30 174649.png" alt=""><figcaption></figcaption></figure> <figure><img src="../../.gitbook/assets/Screenshot 2025-10-30 174836.png" alt=""><figcaption></figcaption></figure></div>

The property controlling this is called Gellayer. The texture is applicable in the Textures array.\
Other important properties are \
CellLayout (Enum): Controls the tiling, possible values are findable in the descriptor tab.\
Scale (Vector 2D): controls the scale, values can be set for both the X and Y direction.\
Translation (Vector 2D): controls the offset, values can be set for both the X and Y direction.<br>
