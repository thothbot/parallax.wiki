# Controls

## Control from a first person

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