# The shading model

This page discusses the shading model, excluding forward custom lighting models

It is important to, before working with materials, to understand Knights shading model.\
On this page you will learn the difference between Knights shading model and generalised PBR.

At the end you will learn how to convert your pbr attributes to work with Knights shading model.

{% hint style="warning" %}
To fully understand what is being discussed on this page you should learn about general shading theory, its recommended to look up terms one does not understand and to read up on this very entry level explanation of pbr: [https://learnopengl.com/PBR/Theory](https://learnopengl.com/PBR/Theory) to understand some of the terminology.<br>
{% endhint %}

## Specular

There is alot wrong with Knights specular handling, the most influencial is the fresnel term.

Knights specular is much stronger then general PBR. Lets look at F0 and F90.\
At F0, specular is about three times too strong. \
To be specific knights specular is ranged `[0, 0.25]`, while PBR has a range of `[0, 0.08]`.

At F90, Knights specular can be approximated as `4 * F0` .

To convert your PBR specular attribute to work with Knights specular attribute you are ought to multiply it by `0.32`. While with PBR its equal to `1.0` .\
It is harder to adjust F90 on deffered.

```hlsl
Knight.Specular = PBR.Specular * F_Schlick(0.32, NoV);
```

## Metalicity

Metals keep (1 - specular) of their albedo, so Knights metallic diffuse can be represented as:\
`Albedo * ( 1 - (Specular * Metalicity)` . While PBR only does `Albedo * ( 1 - Metalicity )` .

Metals adds `4 * Albedo` to the specular hightlight.&#x20;

This can be represented in hlsl like:

```hlsl
float3 specularColor = 
    Specular * lerp(1.0, Albedo * 4.0, Metalicity);
float3 diffuseColor = 
    Albedo * lerp(1.0, saturate(1.0 - Specular), saturate(Metalicity));
```

To convert your PBR metalicity attribute to work with Knights specular attribute use this:

```hlsl
```

## Roughness

Roughness roughly maps 1 : 1 between Knight and PBR.
