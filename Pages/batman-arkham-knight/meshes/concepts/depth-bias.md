---
cover: ../../../.gitbook/assets/image (2).png
coverY: 0
---

# Depth bias

## What is a depth bias?

When a mesh has a depth bias it will render above other meshes regardless if the mesh faces are behind another mesh. Ofcourse this doesnt happen from an unlimited distance.

***

## Cape depth

The **cape mesh** has a depth bias above all other character meshes. So it renders above everything else, this is to combat clipping with the body during gameplay. You can't turn this off and will be enabled all the time.

However, there are tricks to get around this. If you duplicate parts of the character meshes to the cape mesh you can kind off get around this.&#x20;

***

## Head depth

The **main mesh** has a depth bias over the **body mesh**. This means that the **main mesh** (head) renders above the **body mesh**.&#x20;

You can turn this off by adding the **DisableHeadDepthBias** boolean and setting the integer to `7` in the `RAddContentPlayerCharacterMesh` asset.
