# Controls

Controls are used to handle user events, such as mouse move, keyboards events, and make needed operation with a controlled object.

## Description

All controls are inherited from the abstract `Controls` class, which has the following constructor:

```java
    public Controls(Object3D object, Widget widget);
```

Where:
* object - `Object3D` which will be controlled, for example [[Cameras]] objects.
* widget - Widget where control commands are listened. Basically here should be Canvas3d widget.

All controls has the common initialization. The following controls on an example of control from a first person:

```java
class MyScene extends AnimatedScene 
{
    FirstPersonControls controls;
    
    @Override
    protected void onStart()
    {
        this.controls = new FirstPersonControls( camera, getCanvas() );
    }

    @Override
    protected void onUpdate(double duration)
    {
        this.controls.update();
    }
}
```
## Detailed topics

### Control from a first person

### Fly controls

### Trackball Controls
