---
cover: ../../../.gitbook/assets/Screenshot 2025-10-23 233348.png
coverY: 0
---

# Using fresnel to shade metals

We can use fresnel/colour ramps in our materials to achieve specific effects we want to achieve.&#x20;

**For example:**

Metals change colors on angle, where the percieved light is often brighter at F90 then it is at F0. This will require a colour ramp that becomes stronger exponentially the closer you get at f90.\
Similar to [Unreal Substrate](https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-substrate-materials-in-unreal-engine#substrate-slab).

One of the methods is by using one of the physically based formula's like [Gulbrandsen 2014](https://jcgt.org/published/0003/04/03/) or [Lazányi's approximation](https://naos-be.zcu.cz/server/api/core/bitstreams/c2d8b0a7-9947-4458-98e3-d3f8df920153/content). Or just use photoshop, whatever is most convenient for you. \
This guide will use the gulbrandsen's formula to make the fresnel ramp as method because the author of this page has already set this up and is an absolute photoshop noob.

{% hint style="info" %}
**Terminology:**\
F0: where the surface is perpendicular to the camera.\
F90: where the surface normal is 90 degrees from the camera. In other words, at grazing angles relative to the camera view.
{% endhint %}

In this guide we will be recreating the unobtainium metal from the Gulbrandsen method. We will be using the aluminum reflectance values from [https://refractiveindex.info/?shelf=main\&book=Al\&page=Rakic](https://refractiveindex.info/?shelf=main\&book=Al\&page=Rakic) at 565 nanometers.&#x20;

From the Gulbrandsen fresnel formula we can generate a fresnel/colour ramp map.&#x20;

{% hint style="info" %}
We can do this by replacing the angle between the surface and camera direction (Which is represented as **N dot V** or **cos(Theta)** ) by a gradient that goes from 1.0 at the top and 0.0 at the bottom, in unreal engine this gradient can be made by flipping the y channel from the texcoord node.
{% endhint %}

The result of the non colored ramp is this:\
![](<../../../.gitbook/assets/image (49).png>)![](<../../../.gitbook/assets/image (50).png>)

Now we got to add the colors in there we can use that by lerping between the F0 and F90 color depending on the falloff gotten above:\
![](<../../../.gitbook/assets/image (51).png>)![](<../../../.gitbook/assets/image (52).png>)



Now we have our colour ramp map we can put it in the game.\
Choose a master material that multiplies the fresnel with the base color.\
We will set our diffuse to float around primerally 1.0, we can use little variations to add imperfections for example. Ofcourse you can mix and match and use the diffuse map to get more different color variations, the possibilities are endless.\
In the screenshot below a full white diffuse map has been used for convenience.

Next up we are going to set or rougness low and our reflectivity and metalicity high. \
The end result should look something like this:

<figure><img src="../../../.gitbook/assets/image (53).png" alt=""><figcaption></figcaption></figure>

You can clearly see how on grazing angles the metal changes colors, in this example its quite drastic because the unobtainium from the paper goes to green at f90.

When following the same method above for stuff like copper, one can see that by using a fresnel ramp to color your materials you can control falloffs and other specific things better.

<figure><img src="../../../.gitbook/assets/Screenshot 2025-10-23 233348.png" alt=""><figcaption></figcaption></figure>

Now these are examples of physically accurate metals but using a colour ramp can also be used to create some other looking stuff: (Last one is a rainbowy ramp)\
<img src="../../../.gitbook/assets/image (54).png" alt="" data-size="original">![](<../../../.gitbook/assets/Screenshot 2025-10-24 001458.png>)![](<../../../.gitbook/assets/image (55).png>)<br>
