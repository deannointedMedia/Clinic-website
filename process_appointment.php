<?php
if ($_SERVER["REQUEST_METHOD"] !== "POST") {
  header("Location: appointment.html");
  exit;
}

$values = [
  "patient_name" => trim($_POST["patient_name"] ?? ""),
  "email" => trim($_POST["email"] ?? ""),
  "phone" => trim($_POST["phone"] ?? ""),
  "preferred_date" => trim($_POST["preferred_date"] ?? ""),
  "service" => trim($_POST["service"] ?? "")
];

$errors = [];
$allowedServices = ["Primary care", "Family health", "Diagnostics", "Dermatology", "Cardiology", "Physiotherapy"];

if ($values["patient_name"] === "" || strlen($values["patient_name"]) < 2) {
  $errors[] = "Please enter a valid patient name.";
}
if (!filter_var($values["email"], FILTER_VALIDATE_EMAIL)) {
  $errors[] = "Please enter a valid email address.";
}
if (!preg_match("/^[0-9+() -]{7,20}$/", $values["phone"])) {
  $errors[] = "Please enter a valid phone number.";
}

$date = DateTime::createFromFormat("Y-m-d", $values["preferred_date"]);
$validDate = $date && $date->format("Y-m-d") === $values["preferred_date"];
if (!$validDate) {
  $errors[] = "Please choose a valid preferred date.";
} elseif ($values["preferred_date"] < date("Y-m-d")) {
  $errors[] = "The preferred date cannot be in the past.";
}
if (!in_array($values["service"], $allowedServices, true)) {
  $errors[] = "Please select an available service.";
}

if (!$errors) {
  try {
    require_once "db.php";
    $database = getDatabase();
    $statement = $database->prepare(
      "INSERT INTO appointments (patient_name, email, phone, preferred_date, service, created_at)
       VALUES (:patient_name, :email, :phone, :preferred_date, :service, :created_at)"
    );
    $statement->execute([
      ":patient_name" => $values["patient_name"],
      ":email" => $values["email"],
      ":phone" => $values["phone"],
      ":preferred_date" => $values["preferred_date"],
      ":service" => $values["service"],
      ":created_at" => date("Y-m-d H:i:s")
    ]);

    $clinicEmail = "adewunmidarasimi5@gmail.com";
    $clinicSubject = "New BrightCare appointment request";
    $clinicMessage = "Name: " . $values["patient_name"] . "\n"
      . "Email: " . $values["email"] . "\n"
      . "Phone: " . $values["phone"] . "\n"
      . "Preferred date: " . $values["preferred_date"] . "\n"
      . "Service: " . $values["service"];
    @mail($clinicEmail, $clinicSubject, $clinicMessage, "From: BrightCare Clinic <" . $clinicEmail . ">\r\nReply-To: " . $values["email"]);

    $patientSubject = "Your BrightCare appointment request";
    $patientMessage = "Hello " . $values["patient_name"] . ",\n\n"
      . "We received your appointment request for " . $values["preferred_date"] . " ("
      . $values["service"] . ").\n"
      . "The clinic will contact you to confirm availability.\n\n"
      . "BrightCare Clinic";
    @mail($values["email"], $patientSubject, $patientMessage, "From: BrightCare Clinic <" . $clinicEmail . ">");
  } catch (Throwable $exception) {
    $errors[] = "We could not save your request right now. Please call the clinic to book.";
  }
}

$title = "Appointment Request | BrightCare Clinic";
$success = !$errors;
?>
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title><?= htmlspecialchars($title) ?></title><link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="site-header"><div class="container header-inner"><a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">+</span><span>BrightCare Clinic</span></a></div></header>
  <main id="main-content">
    <section class="section"><div class="container">
      <?php if ($success): ?>
        <div class="alert success" role="status">
          <strong>Appointment request received.</strong><br>
          Thank you, <?= htmlspecialchars($values["patient_name"]) ?>. Your preferred date is <?= htmlspecialchars($values["preferred_date"]) ?>.
          We will contact you to confirm availability.
        </div>
      <?php else: ?>
        <div class="alert error" role="alert"><strong>Please correct the following:</strong><ul><?php foreach ($errors as $error): ?><li><?= htmlspecialchars($error) ?></li><?php endforeach; ?></ul></div>
      <?php endif; ?>
      <div class="button-row"><a class="button" href="appointment.html">Return to appointment form</a><a class="button secondary" href="index.html">Return home</a></div>
    </div></section>
  </main>
</body>
</html>
