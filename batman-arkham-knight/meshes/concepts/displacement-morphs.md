# Displacement/Morphs

Some materials support mesh displacement.\
Displacement in this case means changing the position of vertices.\
It's in spirit the same as morphs.

A good example of a material that supports this is Batmans head material. When Batman has his cowl on, the head is morphed.

Another material that uses morphs are capes:<br>

<figure><img src="../../../.gitbook/assets/image (15).png" alt=""><figcaption></figcaption></figure>

## How does it work?

The vertex color holds the morph delta. This is the difference in vertice position from the original mesh and the morphed mesh.\
The delta is normalised and remapped to a \[0, 1] range.

The normalisation is controlled by a parameter. The name may vary, but usually its called **Vector\_Displacement\_Value(From Max)**. For capes it's called **max\_distance**.

Along this there is a parameter that toggles the morphs. For Batmans head it's called **DeCowl\_Multiplier**. For capes it's **Cape\_Glide\_Toggle**, be aware that this parameter also handles other things in the cape material.

Read more about the cape material here

## How to make them?

Up until recent we had to manually bake the displacement on the vertex colors. Luckily an easy to use blender plugin has been developed by Dodie that automates the process. Which can be downloaded [here](https://github.com/TheDodylectableX/io_dody_shortcuts).

And for the people who use Maya Kbachani also luckily developed a tool that can be downloaded [here](https://cdn.discordapp.com/attachments/1191874940736118814/1258836858927054858/Vertex_Paint_Deformer_Tool_for_AK_Maya.zip?ex=691c03ef\&is=691ab26f\&hm=83de1fa017fda8771e5d38f716b1b8d829295131381ba006126e428a06c1dc66&).
