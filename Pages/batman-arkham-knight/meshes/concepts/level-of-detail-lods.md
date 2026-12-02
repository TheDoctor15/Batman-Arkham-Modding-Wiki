# Level Of Detail (LOD's)

LOD stand for Level Of Detail. \
In Arkham Knight there are 3 LOD levels for charachters.

The basics of LOD's are when you move the camera a certain distance away, the detail of the charachter changes to a lower detail model. Which is alright cause the more we are away of something the less detail we need to see.

## Shadows and Reflections

But what you might not know is that LOD's in Arkham Knight are used for some other things too. Shadows and reflections.

* LOD0 is your highest detail model, thats it.
* LOD1 should have a bit less detail and is used to draw your charachters shadows
* LOD2 is the lowest detail model. This LOD is used for reflections.

<div align="left"><figure><img src="../../../.gitbook/assets/image.png" alt=""><figcaption><p>Usage of LOD1</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (1).png" alt=""><figcaption><p>Usage of LOD2</p></figcaption></figure></div>

## LODInfo

### Displayfactor

But thats not all. In the skeletalmesh properties you will find a struct called LODInfo. We wanna look at the displayfactor. The displayfactor tells us over what distance is what LOD rendered. How higher the number the more distance it takes for your next LOD to render. If we input a negative number for the display factor the LOD will never render. This is because the camera can never be a negative distance away from the player. Disclaimer: This wont work for the shadows and reflection. So I do encourage making LOD's for your charachters.

### LOD hysteresis

In the same struct we find the LOD hysteresis. This is for the smoothness of the transition between lods. A low number is an hasty transition. Which you find usually in Arkham Knight.

### Has been simplified

This one speaks for itself. If it has a lower amount of poly's then your LOD0 then it has been simplified. There is no reason to toy with the bool honestly.
