---
cover: ../../../.gitbook/assets/image (4).png
coverY: 0
---

# Rocksteady's Satin/Silk Shading

Satin and silk fabrics look quite unique, take for example the screenshot below:

<figure><img src="../../../.gitbook/assets/image (60).png" alt="" width="563"><figcaption></figcaption></figure>

For the attentive reader of this wiki you notice that this screenshot is quite similar to the one used in the anisotropy page on here. This is why before you start we recommend you to have read that page:

{% content-ref url="../concepts/anisotropy/" %}
[anisotropy](../concepts/anisotropy/)
{% endcontent-ref %}

***

## The shading

Here you will be walked trough the different parts&#x20;

### Anisotropy

The anisotropic highlights on the fabric are the same color as the fabric color. To get the same effect ingame you need to focus on the second aniso layer. This is because, as stated on the anisotropy page, the second aniso layer gets multiplied by the **colour map**. So in simple terms, the highlight takes on the same colour as the **coulor map**. \
The first aniso layer doesn't do this, it just adds onto the base color, which results into a white anisotropic highlight. We want to reduce this effect a little, so we want a lower thin first layer aniso brightness value.

From the first screenshot we also notice that the anisotropic highlight is quite harsh. So we wan't a high aniso brightness value.

For the **Anisotropic Ramp** you need a ramp with a smooth falloff. Take for example:\
`Character_Shared_BM3\Maps\Aniso_ramp_D` OR `Joker_Executive\Maps\Aniso_ramp_satin_D`

#### Values from the Adam West Batsuit

A great base for the anisotropy is the Adam West Batsuit. Here are the values for easy copy pasting:\
Anisotropic Ramp: `Character_Shared_BM3\Maps\Aniso_ramp_D`\
Fake Aniso Brightness: `0.02`\
Fake Aniso Brightness2: `6.0`

### Metalicity

From the first screenshot on this page we see that the symmetrical specular highlights also share the same color as the base color, so we want to get rid of the white specular highlights.

We can use metalicity for this. Metalicity puts the base color into the specular highlights.&#x20;

Its recommended to use full metalicity for this, as we want no white specular highlights at all.\
Use for both the **R-map** and **Metalicity\_Multiplier** a value of `1.0` or higher, depending on the effect you  want to achieve. JL3000 uses a value of `5.0` for example.

In the following screenshots we see the result of that (No metalicity vs full metalicity)

<div><figure><img src="../../../.gitbook/assets/image (61).png" alt=""><figcaption><p>No metalicity</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (62).png" alt=""><figcaption><p>Full 1.0 metalicity</p></figcaption></figure></div>

### Configuration

The values recommended here are just a guideline and are by no means definitive. Modifying the values to make them look the best for your situation is always recommended.

***

## Examples of satin/silk shading ingame

<figure><img src="../../../.gitbook/assets/image (3).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (4).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (63).png" alt=""><figcaption></figcaption></figure>
