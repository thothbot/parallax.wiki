# Shadow map plugin

This is internal plugin which adds shadow to scene.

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

Using the same lights, you can switch Shadow to Hard Shadows. 
In this case the transition from lit to shadowed regions is "hard": either something is 
100% in shadow, or 100% lit. Hard shadows are faster to render but often they look less realistic.

```java

    // By default it is true
	shadowMap.setSoft(false);
	
```

#### Shadow Cascade

Cascaded shadow maps are the best way to combat one of the most prevalent errors with shadowing: perspective aliasing. 

Cascaded shadows work by dividing viewing area into progressively larger portions and using the same 
size shadow map on each. 
The result is that objects close to the viewer get more shadow map pixels than objects far away.

```java
	// By default it is false
	shadowMap.setCascade(true);
```

#### Debug shadow camera

If you wish to see shadow camera, for debug purpose, you can enable it by the following method: 

```java
	// By default it is false
	shadowMap.setDebugEnabled(true);
```

