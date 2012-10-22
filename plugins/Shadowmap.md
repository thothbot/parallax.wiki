# Shadow map plugin

This is internal plugin which adds shadow into scene.

This plugin is available in the `core` package.

## How to use

You should initialize shadow map plugin in the `AnimatedScene` instance

```java
	@Override
	protected void onStart()
	{
		ShadowMap shadowMap = new ShadowMap(getRenderer(), getScene());
	}
```

### Configuration methods

#### Hard vs Soft shadows

On the image is soft shadow.

[[images/shadow_soft.jpg]]

Using the same lights, you can switch Shadow to Hard Shadows. 
In this case the transition from lit to shadowed regions is "hard": either something is 
100% in shadow, or 100% lit. Hard shadows are faster to render but often they look less realistic.

```java

    // By default it is true
	shadowMap.setSoft(false);
	
```

#### Shadow Cascade

Cascaded shadow maps are the best way to combat one of the most prevalent errors with shadowing: perspective aliasing. 

[[images/shadow_hard_nocascade.jpg]]

Cascaded shadows work by dividing viewing area into progressively larger portions and using the same 
size shadow map on each. 
The result is that objects close to the viewer get more shadow map pixels than objects far away.

```java
	// By default it is false
	shadowMap.setCascade(true);
```

#### Debug shadow map

For debug purpose you may want to see the field where scene objects can cast or receive shadow.
 
[[images/shadow_debug.jpg]]
 
You can enable debugging by the following method:

```java
	// By default it is false
	shadowMap.setDebugEnabled(true);
```

With visible shadow camera (see below) the image will be the following:

[[images/shadow_debug_camera.jpg]]
