# Character Meshes

## Main Mesh

The main mesh contains the head, it usually has all the facefx bones + the body mesh bones.\
This mesh has something called Head Depth Bias, check out what that is [here](concepts/depth-bias.md#head-depth).

<div align="left"><figure><img src="../../.gitbook/assets/image (9).png" alt="" width="375"><figcaption></figcaption></figure></div>

## Body Mesh

The body mesh contains the body, it usually doenst contain any facefx bones.

<div align="left"><figure><img src="../../.gitbook/assets/image (10).png" alt="" width="375"><figcaption></figcaption></figure></div>

## Cape Mesh

The cape mesh contains the cape, it has all cape bones + a few body bones.\
This mesh has something called Cape Depth Bias, check out what that is [here](concepts/depth-bias.md#cape-depth).

<div align="left"><figure><img src="../../.gitbook/assets/image (11).png" alt="" width="375"><figcaption></figcaption></figure></div>

## Belt Mesh

The belt mesh uses the skeletal mesh class but actually behaves as a static mesh. This mesh only appears at one moment in the entire game, that is during the sacrifice cutscene where Batman puts his belt on the table.

As courtesy of RRe36 we have [this fbx file](https://cdn.discordapp.com/attachments/1191874940736118814/1193538646452731934/Bm_BakedBeltPose.fbx?ex=691bc43c\&is=691a72bc\&hm=1313892f839fc2776edf934a26ab71656ccf51d62d6e1fbbf79641cb3d1e5cae&) to bake in the correct belt pose.

## Extra mesh

Sometimes a character supports extra meshes, take for example: Hush, Azreal and Joker.
