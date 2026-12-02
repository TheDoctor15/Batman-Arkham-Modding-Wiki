# Head

This page is about `Character_Shared_BM3\Materials\SKIN_DECOWL_MASTER_MAT` and similarly setup materials.

***

## R - map

R: Subsurface scattering mask\
G: Roughness map\
B: Specular map

***

## Subsurface scattering

Arkham Knight's SSS is fairly simple and controlled by 4 parameters. It represents light that hits the skin and scatters beneath it's surface, hence its name.

**SSS\_Colour\_Texture** - Color tint of the SSS\
**SSS\_Multiplier** - Drives intensity of the SSS\
**SSS\_Radius\_Minimum** - Minimum radius of the SSS\
**SSS\_Radius** - Radius of the SSS

{% hint style="info" %}
The **radius** is how far the light passes trough the skin before it gets scattered/bounced back.
{% endhint %}

***

### Tranmission

Transmission refers to light passing trough a surface. In this case it refers to how much light will pass trough the skin. Read about transmission [here](../concepts/transmission.md).

The transmission map is in the alpha channel of the **SSS\_Colour\_Texture**.\
Where a value of 1 refers to a 100% skin transmission effect and a value of 0 to 0% skin transmission effect. \
There is also a scalar parameter that controls the transmission intensity. This scalar is also called `transmission_intensity`.

***

## Wrinkles

{% hint style="danger" %}
In order for wrinkles to update, their SkeletalMesh need a **RSkeletalMeshDrivenMaterialParameterConfig**\
WBM's Meshes do **NOT have** wrinkles configured.&#x20;
-------------------------------------------------------
{% endhint %}

Head materials have different wrinkle normal maps for compression and extension. They simply get blended between eachother by a wrinkle mask whenever certain bones move in a specific pre-defined range (facial anims).

WrinkleMasks are a big texture with multiple masks split into 4x4 quadrants (16 different maps) into the **G** and **B** channel. The **R** channel is often undefined or used for something else (example: veins mask for batman's head).

<div><figure><img src="../../../.gitbook/assets/image (36).png" alt="" width="375"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (37).png" alt="" width="375"><figcaption></figcaption></figure></div>

***

## Common features

### Microbumps

Read about Microbumps [here](../concepts/microbumps.md).

### Displacement

This material supports mesh displacement. The head gets displaced when Batman is wearing his cowl. Learn everything about mesh displacement [here](../../meshes/concepts/displacement-morphs.md).





