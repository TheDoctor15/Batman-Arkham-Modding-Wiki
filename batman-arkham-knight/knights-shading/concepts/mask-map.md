---
description: Beginner
---

# Mask - Map

Sometimes you want to disable certain material effects on specific places on the UV. The mask map is used for this.&#x20;

Masks basically influence the amount of a certain effect appears on the pixel. The brighter the value on the mask the more the effect appears. And the opposite, the darker the value on the mask the less the effect appears.

Most Mask textures are just simply black and white, like a boolean. The names usually also speak for themselves. Below some different masks that might be a little more complicated.

## MB\_AN\_FR\_Masks

This mask, masks like the name suggests Micorbumps, Aniso and Fresnel.\
It's basically 3 masks put into one texture.\
These masks use 3 channels for this:

* Red; Microbump mask
* Green; Anisotropy mask
* Blue: Fresnel mask

