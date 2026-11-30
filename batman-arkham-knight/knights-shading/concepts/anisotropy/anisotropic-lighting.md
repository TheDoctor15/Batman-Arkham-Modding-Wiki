# Anisotropic Lighting

## What is Anisotropic Lighting?

Anisotropic Lighting is where anisotropic (specular) highlights are actually regarded as a specular highlight. (Unlike Fake Aniso)

Anisotropy is a specular highlight, this is why its most important that anisotropy is handled as a specular highlight. \
Fake Aniso only uses the base color, which is super physically inaccurate and looks weird during different lighting situation.

***

## How does it work?

The great thing is that specular anisotropy is native to unreal engine 3 so read the page below to know everything about it:

{% embed url="https://docs.unrealengine.com/udk/Three/AnisotropicLighting.html" %}

***

## Usage

Materials like Jason Todd and hair use this.
