<?php
$name = $age = $email = "";
$error = "";

if(isset($_POST['submit'])) {

    if(empty($_POST['name']) || empty($_POST['age']) || empty($_POST['email'])) {
        $error = "All fields are required!";
    } else {
        $name = htmlspecialchars($_POST['name']);
        $age = htmlspecialchars($_POST['age']);
        $email = htmlspecialchars($_POST['email']);
    }
}
?>

<!DOCTYPE html>
<html>
<head>
    <title>Registration Form</title>
</head>
<body>

<h2>Register</h2>

<p style="color:red;"><?php echo $error; ?></p>

<form method="POST">
    <input type="text" name="name" placeholder="Name"><br><br>
    <input type="number" name="age" placeholder="Age"><br><br>
    <input type="email" name="email" placeholder="Email"><br><br>
    <button type="submit" name="submit">Register</button>
</form>

<?php if($name && $age && $email): ?>
    <h3>Submitted Data:</h3>
    <p>Name: <?php echo $name; ?></p>
    <p>Age: <?php echo $age; ?></p>
    <p>Email: <?php echo $email; ?></p>
<?php endif; ?>

</body>
</html>