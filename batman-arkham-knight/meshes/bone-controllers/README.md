# Bone controllers

Bone controllers are used to influence the real time behavior of a bone. Bone controllers will be called skeleton or bone constraints going further.

If you have a hard time figuring out how specific things work and/or are set up when following this wiki we recommend looking at mods that utilize them or Playable\_Batman\_Pristine\_SF.upk which has alot of constraints.

## Applying skeleton constraints

In our skeletal mesh we can add the SkelControls array property to it. Make sure the EnableSkelControls Boolean has be enabled, All the playable character meshes and batmobiles have this already enabled.

In the SkelControls array we can reference an AnimTree. Inside our referenced AnimTree we can add the SkelControlLists array property. Here we can add an SkelControlListHead item.\
This has the following important properties:&#x20;

<table><thead><tr><th width="173">Property</th><th width="142">Type</th><th>Explanation</th></tr></thead><tbody><tr><td>BoneName</td><td>Name</td><td>This is the bone we want to influence with our constraint.</td></tr><tr><td>ControlHead</td><td>Object Reference</td><td>This references to our constraint asset.</td></tr></tbody></table>

***

## Using multiple constraints

Instead of adding more items inside the SkelControlLists array for the same bone, we can use the **NextControl** property every constraint type explained below has.

With that property you reference the next constraint you want to be applied to the bone.

***

## Skeleton constraint types

In this section we will go about the two most important and most used constraint types.

### Feed Constraint

Class name: `RSkelControl_FeedConstraint`.

The feed constraint can remap bone rotation and translation, this is very useful for making knee, elbow, and shoulder pads. This constraint modifies a bone's behaviour depending on how another bone behaves. Eg: If bone A rotates by 45 degrees, let bone B rotate 90 degrees.

We call the behaviour from A the source. The responding behaviour from B is called the destination.

#### Properties:

<table><thead><tr><th width="157.60003662109375">Property</th><th width="84.79998779296875">Type</th><th>Explanation</th></tr></thead><tbody><tr><td>SourceBoneName</td><td>Name</td><td>Name of the source bone</td></tr><tr><td>SourceType</td><td>Enum</td><td><p>Tells us whether we are looking at the rotation or translation of the source bone.</p><p>Allowed inputs are:</p><p>ROT_Rotation<br>ROT_Translation<br>ROT_MAX<br>(ROT stands for Rotation Or Translation)</p></td></tr><tr><td>SourceAxis</td><td>Enum</td><td><p>Tells us what axis of the source bone we are looking at.</p><p>Allowed inputs are:</p><p>SIMPLEAXIS_X<br>SIMPLEAXIS_Y<br>SIMPLEAXIS_Z<br>SIMPLEAXIS_MAX</p></td></tr><tr><td>DestinationType</td><td>Enum</td><td><p>Tells whether if we are modifying the rotation or translation values.<br>Allowed inputs are:</p><p>ROT_Rotation<br>ROT_Translation<br>ROT_MAX<br>(ROT stands for Rotation Or Translation)</p></td></tr><tr><td>DestinationAxis</td><td>Enum</td><td><p>Tells us to what axis we should apply the modification to.<br>Allowed inputs are:</p><p>SIMPLEAXIS_X<br>SIMPLEAXIS_Y<br>SIMPLEAXIS_Z<br>SIMPLEAXIS_MAX</p></td></tr><tr><td>SourceRange</td><td>Struct</td><td>The range of the source bone we are looking at in degrees<br>Min: (float) lower range value<br>Max: (float) upper range value<br>ClampToMin: (Boolean)) Should the rotation be clamped to the min.<br>ClampToMax: (Boolean)) Should the rotation be clamped to the max range value.</td></tr><tr><td>DestinationRange</td><td>Struct</td><td>The destination range we will remap the source range to.<br>Min: (float) lower range value<br>Max: (float) upper range value</td></tr><tr><td>Euler</td><td>Boolean</td><td>Set to true to use an euler representation, otherwise use gimbal.</td></tr><tr><td>ControlName</td><td>Name</td><td>A description or name you can give to your constraint</td></tr></tbody></table>

### Position Constraint

Class name: `RSkelControl_PositionConstraint`.

Position constraints copies the position and/or the rotational delta of the source bone onto the destination bone.

You can also let the destination bone follow the delta's of multiple bones.\
The amount of influence a source bone has can be set by the weight property.

You can see it as parenting a bone to another bone.

#### Properties:

<table><thead><tr><th width="155">Property</th><th width="89">Type</th><th>Explanation</th></tr></thead><tbody><tr><td>SourceBones</td><td>Array</td><td>Name: (String) source bone name<br>Weight: (Float) the amount of influence the source bone has</td></tr><tr><td>ApplyPosition</td><td>Boolean</td><td>If the destination bone should copy the position delta of the source bone or not</td></tr><tr><td>ApplyOrientation</td><td>Boolean</td><td>If the destination bone should copy the rotational delta of the source bone. <br>If the ApplyPosition bool is set to true the pivot is set at the source bone, if its false then the pivot will be at the destination bone</td></tr></tbody></table>
