---
hidden: true
tags:
  - advanced
---

# Getting around energy conservation

{% hint style="danger" %}
This page requires prior knowledge of the basics of a PBR BRDF\
It is recommended that if you are new to modding Arkham Knight that you come back later
{% endhint %}

Yes, you read the title of this page right. In this page we will get rid of the energy conservation between the diffuse and specular when using metalicity.

To make this clearer, in PBR when a surface is a non-dielectric (metallic) energy from the diffuse gets transferred into the specular. Darkening the diffuse and coloring the normally white specular with diffuse energy.

But what if we dont want the diffuse to darken but rather use a seperate texture for F0 and another one for the base color?

{% hint style="success" %}
We can actually use seperate textures for the whole F0 highlight, this is an \
F0 map (vec3)\
Normal map (vec3)\
Rmap (Metal, Roughness, Reflectivity)

And seperate textures for the base color\
Diffuse map (vec3)\
Normal map (vec3)\
Rmap (Metal, Roughness, Reflectivity)
{% endhint %}

## How do we achieve this?

Let me introduce you to the idea: instead of using one material, we are going to use two materials.\
One for the F0 highlight, and one for the base color.

### Setting up the mesh

Using two materials means that&#x20;



## Whats the point?

With this method we can, instead of having a scalar specular attribute, have a vec3 specular attribute. Which we can call Specular Color.

This method allows us to have colored F0 speculars for dielectrics.
