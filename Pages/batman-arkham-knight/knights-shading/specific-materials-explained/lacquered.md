# Lacquered

This page is about `Batman_BM3_V2_Materials\Materials\Batman_BM3_V2_Lacquered_Master_MAT`.

***

Its intended purpose and main use is for lacquered materials. It works by having the (fake) anisotropic highlights go on an under layer normal, while the main specular highlights and lacquered fresnel go on the top layer normal.

![](<../../../.gitbook/assets/image (29).png>) ![](<../../../.gitbook/assets/image (30).png>) ![](<../../../.gitbook/assets/image (31).png>)

{% hint style="warning" %}
## **Normal\_Map\_Lacquer uses a BC5 Texture Sampler**
{% endhint %}

***

## R-Maps

Just like having two normal maps, the lacquered material uses two R-maps.\
**Ref\_n\_Rough\_Map**

* **R:** [Aniso orientation mask](lacquered.md#anisotropy)
* **G:** Roughness map
* **B:** Reflectivity map

Now the **Underlayer\_Ref\_n\_Rough\_Map** is what you expected by the information above for handling the Fake Aniso brightness.

* **R:** [Fresnel mask](lacquered.md#fresnel)
* **G:** Aniso 1 mask
* **B:** Aniso 2 mask

***

## Anisotropy

Fake Aniso documentation can be found [here](../concepts/anisotropy/fake-aniso.md).

Aniso 1 and Aniso 2 are masked by the **G** and **B** channel of **Underlayer\_Ref\_n\_Rough\_Map** respectivel&#x79;**.**\
Has 2 different aniso orientation scalars. Interpolated using the **R** channel from the **Ref\_n\_Rough\_Map**.

**fake aniso orientation**\
**fake aniso orientation2**

Example:\
A value of 0 in the mask will correspond to **fake aniso orientation**.\
A value of 1 in the mask will correspond to **fake aniso orientation2**.

<div align="left" data-full-width="false"><figure><img src="../../../.gitbook/assets/Screenshot 2025-06-27 011944.png" alt="" width="320"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (17).png" alt="" width="320"><figcaption></figcaption></figure></div>

Also example of anisotropy with different normals:

<div><figure><img src="../../../.gitbook/assets/image (33).png" alt="" width="375"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (32).png" alt="" width="375"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (34).png" alt="" width="375"><figcaption></figcaption></figure></div>

***

## Fresnel

This material makes use of a **Colour\_Ramp\_Map**. It acts as a multiplier for the base color and is masked by the R channel from the **Underlayer\_Ref\_n\_Rough\_Map**.

Read more about Fresnel [here](../concepts/fresnel-colour-ramps/).
